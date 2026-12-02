# /// script
# requires-python = ">=3.10"
# dependencies = ["markdown>=3.6", "pyyaml>=6"]
# ///
"""(Re)build content/, data/ and labs/ from the LLM study vault (read-only source).

Usage:  uv run scripts/sync_content.py [--source "/path/to/Notes/LLM"]

What it does
  * maps the vault's "week N" directories (literal space) to content/week-N/
  * copies notes, exam guides, question banks, study figures, concept notes, the Knowledge Map,
    the question index and study guide, ELI12 notes (when present), and the exam-paper
    extractions with their scan images
  * converts Obsidian wikilinks ([[x]], [[x|alias]], [[x#anchor|alias]], escaped pipes in tables)
    into relative Markdown links; heading anchors into the question banks become the stable
    question ids (da5004_<paper>--q<n>)
  * rewrites image/link paths that contain spaces or point at the wrong directory
  * writes data/topics.json, data/routing.json and scripts/dup_overrides.json
    (exact-duplicate groups; no record is ever removed from a bank)
  * writes content/archive-later-weeks.md and content/how-this-was-checked.md
  * copies the runnable lab scripts into labs/ (mirroring the vault layout)

The third-party ebook (sources/ebook/, ebook-discrepancies.md) is never copied.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import sys
from pathlib import Path
from urllib.parse import quote, unquote

import yaml
from markdown.extensions.toc import slugify

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
DATA = ROOT / "data"
LABS = ROOT / "labs"
DEFAULT_SRC = Path(__import__("os").environ.get("LLM_SOURCE", "../Notes/LLM"))
WEEKS = (1, 2, 3, 4, 5, 7, 8)
# The reviewed extension moves the model-design survey question Q142 from W2
# to W8. Publish it once, in the corrected week; keep the source vault intact.
EXPECTED = {1: 73, 2: 64, 3: 36, 4: 67, 5: 70, 7: 49, 8: 37}
RECLASSIFIED_ID = "da5004_2025T2_ET_FN--q142"
WEEK_KINDS = ("notes", "exam-focused-notes", "exam-questions")
PLAIN_ONLY = {"decisions", "ebook-discrepancies"}  # internal logs / third-party material: keep the text only

warnings: list[str] = []
stats: dict[str, int] = {}

CODE_SPLIT = re.compile(r"(^````.*?^````[ \t]*$|^```(?!`).*?^```[ \t]*$|^~~~.*?^~~~[ \t]*$|`[^`\n]+`)", re.S | re.M)
WIKI = re.compile(r"\[\[(.+?)\]\]")
MDLINK = re.compile(r"(!?)\[((?:[^\[\]]|\[[^\[\]]*\])*)\]\((<[^>]+>|[^)\s]+)((?:\s+\"[^\"]*\")?)\)")
ANCHOR_HEAD = re.compile(r'<a id="([^"]+)"></a>\s*\n###\s+(.+)')


def outside_code(text: str, fn) -> str:
    parts = CODE_SPLIT.split(text)
    return "".join(p if i % 2 else fn(p) for i, p in enumerate(parts))


def split_fm(text: str) -> tuple[str, str]:
    m = re.match(r"\A---\s*\n.*?\n---\s*\n", text, re.S)
    return (text[:m.end()], text[m.end():]) if m else ("", text)


def title_of(text: str, fallback: str) -> str:
    fm, body = split_fm(text)
    if fm:
        try:
            t = (yaml.safe_load(fm.strip().strip("-")) or {}).get("title")
            if isinstance(t, str) and t.strip():
                return t.strip()
        except yaml.YAMLError:
            m = re.search(r"^title:\s*(.+)$", fm, re.M)
            if m:
                return m.group(1).strip().strip('"')
    m = re.search(r"^#\s+(.+)$", body, re.M)
    return m.group(1).strip() if m else fallback


# --------------------------------------------------------------------------- plan
def plan(src: Path) -> dict[str, Path]:
    """dest path (relative to content/) -> source file."""
    files: dict[str, Path] = {}
    for n in WEEKS:
        wd = src / f"week {n}"
        for kind in WEEK_KINDS:
            f = wd / f"week-{n}-{kind}.md"
            if not f.exists():
                sys.exit(f"missing required source file: {f}")
            files[f"week-{n}/week-{n}-{kind}.md"] = f
        priority = wd / f"week-{n}-quiz-2-essential-pyqs.md"
        if priority.exists():
            files[f"week-{n}/week-{n}-quiz-2-essential-pyqs.md"] = priority
        for f in sorted((wd / "assets").glob("*.png")):
            files[f"week-{n}/assets/{f.name}"] = f
        guide = wd / f"week-{n}-eli12.md"
        if guide.exists():
            files[f"eli12/week-{n}-eli12.md"] = guide
        for f in sorted((wd / "codeblocks").glob("*")):
            if f.suffix in (".py", ".txt") and not any(x in f.name for x in ("make_solutions", "build_worked_answers")):
                files[f"week-{n}/codeblocks/{f.name}"] = f
    for f in sorted((src / "notes" / "concepts").glob("*.md")):
        if f.name not in ("MANIFEST.md", "NOTES.md"):
            files[f"notes/concepts/{f.name}"] = f
    for name in ("Knowledge-Map.md", "exam-question-index.md", "exam-study-guide.md", "weeks-5-8-pyq-index.md", "weeks-5-8-needs-review.md", "quiz-2-priority-sets.md"):
        files[name] = src / name
    eli = src / "eli12"
    if eli.is_dir():
        for f in sorted(eli.rglob("*")):
            if f.is_file() and not f.name.startswith("."):
                files[f"eli12/{f.relative_to(eli).as_posix()}"] = f
    ep = src / "sources" / "exam-papers"
    files["sources/exam-papers/weeks-5-8-review.json"] = ep / "weeks-5-8-review.json"
    for f in sorted(ep.glob("da5004_*.md")):
        files[f"sources/exam-papers/{f.name}"] = f
    for f in sorted((ep / "assets").rglob("*")):
        if f.is_file() and f.suffix.lower() in (".png", ".jpg", ".jpeg", ".webp", ".svg"):
            files[f"sources/exam-papers/assets/{f.relative_to(ep / 'assets').as_posix()}"] = f
    for dest in files:
        assert "ebook" not in dest.lower(), dest
    return files


# --------------------------------------------------------------------------- link conversion
class Linker:
    def __init__(self, src: Path, files: dict[str, Path], texts: dict[str, str]):
        self.src = src
        self.files = files
        self.by_abs = {p.resolve(): d for d, p in files.items()}
        self.stems: dict[str, str] = {}
        self.titles: dict[str, str] = {}
        for dest in files:
            if dest.endswith(".md"):
                stem = dest.rsplit("/", 1)[-1][:-3].lower()
                if stem in self.stems:
                    warnings.append(f"duplicate stem {stem}: {self.stems[stem]} / {dest}")
                self.stems[stem] = dest
                self.titles[dest] = title_of(texts[dest], stem)
        self.extra_stems: dict[str, str] = {}  # generated pages
        # heading text -> question id, per bank
        self.heading_ids: dict[str, dict[str, str]] = {}
        for n in WEEKS:
            d = f"week-{n}/week-{n}-exam-questions.md"
            self.heading_ids[d] = {h.strip(): i for i, h in ANCHOR_HEAD.findall(texts[d])}
        self.wiki_ok = self.wiki_plain = self.wiki_left = self.paths_fixed = self.ebook_links_dropped = 0

    @staticmethod
    def rel(dest_from: str, dest_to: str) -> str:
        import posixpath
        return quote(posixpath.relpath(dest_to, posixpath.dirname(dest_from) or "."))

    def add_generated(self, dest: str, title: str):
        self.extra_stems[dest.rsplit("/", 1)[-1][:-3].lower()] = dest
        self.titles[dest] = title

    def wikilinks(self, text: str, cur: str) -> str:
        def sub(m: re.Match) -> str:
            inner = m.group(1)
            if "\n" in inner:
                return m.group(0)
            alias = None
            mm = re.search(r"\\?\|", inner)
            if mm:
                alias = inner[mm.end():]
                inner = inner[:mm.start()]
            target, _, anchor = inner.partition("#")
            target = target.strip()
            stem = target.rsplit("/", 1)[-1]
            stem = stem[:-3] if stem.endswith(".md") else stem
            key = stem.lower()
            if key in PLAIN_ONLY:
                self.wiki_plain += 1
                return alias or stem
            dest = self.stems.get(key) or self.extra_stems.get(key)
            if dest is None:
                self.wiki_left += 1
                return m.group(0)
            if anchor.strip() in (RECLASSIFIED_ID, "2025 T2 End Term FN, Q142") and dest == "week-2/week-2-exam-questions.md":
                dest = "week-8/week-8-exam-questions.md"
            frag = ""
            if anchor.strip():
                a = anchor.strip()
                hid = self.heading_ids.get(dest, {})
                if a in hid:
                    frag = "#" + hid[a]
                elif re.match(r"da5004_\w+--q\d+", a):
                    frag = "#" + a
                else:
                    frag = "#" + slugify(a, "-")
            label = (alias if alias is not None and alias != "" else self.titles.get(dest, stem)).strip()
            label = label.replace("[", "(").replace("]", ")")
            self.wiki_ok += 1
            return f"[{label}]({self.rel(cur, dest)}{frag})"

        return outside_code(text, lambda t: WIKI.sub(sub, t))

    def paths(self, text: str, cur: str, src_file: Path) -> str:
        def sub(m: re.Match) -> str:
            bang, label, raw, title = m.groups()
            target = raw[1:-1] if raw.startswith("<") else raw
            if re.match(r"^[a-z][a-z0-9+.-]*:", target, re.I) or target.startswith("#"):
                return m.group(0)
            path, hash_, frag = target.partition("#")
            if frag == RECLASSIFIED_ID and "week-2-exam-questions" in path:
                return f"{bang}[{label}]({self.rel(cur, 'week-8/week-8-exam-questions.md')}#{frag}{title})"
            path = unquote(path)
            import posixpath
            if posixpath.normpath(posixpath.join(posixpath.dirname(cur) or ".", path)) in self.titles:
                return m.group(0)  # already points at a synced or generated page
            cand = (src_file.parent / path).resolve()
            hit = self.by_abs.get(cand)
            if hit is None and "/assets/da5004_" in "/" + path:
                tail = path[path.index("assets/"):]
                alt = (self.src / "sources" / "exam-papers" / tail).resolve()
                hit = self.by_abs.get(alt)
            if hit is None and cand.exists() and "ebook" in cand.as_posix().lower():
                self.ebook_links_dropped += 1
                return label if not bang else ""
            if hit is None:
                gen = self.stems.get(path.rsplit("/", 1)[-1][:-3].lower()) if path.endswith(".md") else None
                if gen is None:
                    warnings.append(f"{cur}: unresolved local link {target}")
                    return m.group(0)
                hit = gen
            new = self.rel(cur, hit)
            if new != quote(path):
                self.paths_fixed += 1
            return f"{bang}[{label}]({new}{hash_}{frag}{title})"

        return outside_code(text, lambda t: MDLINK.sub(sub, t))


# --------------------------------------------------------------------------- special pages
def patch_knowledge_map(text: str) -> str:
    reps = [
        ("Notes available; bank planned", "Notes, exam guide and question bank"),
        ("- [[exam-question-index]] and [[exam-study-guide]] are planned resources; weekly question banks are also planned.",
         "- [[exam-question-index]] lists every paper and how each question was routed; [[archive-later-weeks]] holds the questions "
         "that belong to later weeks; [[exam-study-guide]] ranks topics by how often they were tested. Each week has its own question bank."),
    ]
    for a, b in reps:
        if a not in text:
            warnings.append(f"Knowledge-Map patch not applied: {a[:50]}")
        text = text.replace(a, b)
    text = re.sub(r"^- `LLM/sources/` contains the ebook.*$",
                  "- [[how-this-was-checked]] summarises the verification of routing, banks and links. The course ebook is a third-party "
                  "document and is not republished; the notes cite its page numbers. The extracted exam papers and their scans are in the paper archive.",
                  text, flags=re.M)
    return text


def split_index(text: str) -> tuple[str, str]:
    marker = "## Archived questions grouped by likely later week and reason"
    i = text.find(marker)
    if i < 0:
        sys.exit("exam-question-index.md: archive section not found")
    return text[:i], text[i:]


def build_archive_page(src: Path, archive_md: str, index_head_fm: str) -> str:
    ep = src / "sources/exam-papers"
    old = {r["id"]: r for r in json.loads((ep / "routing.json").read_text())["records"]}
    review = {r["id"]: r for r in json.loads((ep / "weeks-5-8-review.json").read_text())["records"]}
    remaining = [r for qid, r in old.items() if r["week"] == "archive" and review[qid]["status"] != "included"]
    stats["archive_ids"] = len(remaining)
    lines = ["---", 'title: "Archive: questions outside the published weeks"', "status: complete", "---", "", "# Questions outside the published weeks", "",
             "**Navigation:** [[weeks-5-8-pyq-index]] · [[exam-question-index]] · [[weeks-5-8-needs-review]]", "",
             f"{len(remaining)} of the 488 academic paper occurrences remain outside the 396 published bank entries. Week 6 has no taught content. The truncated question stays unclassified; detailed later-week material is retained here for future study.", "",
             "| Paper question | Likely week | Reason |", "| :--- | :--- | :--- |"]
    for r in remaining:
        paper, _, question = r["id"].partition("--")
        reason = review[r["id"]]["reason"] if review[r["id"]]["status"] == "needs_review" else r.get("archive_reason", "Outside published scope")
        lines.append(f'| [`{r["id"]}`](sources/exam-papers/{paper}.md#{question}) | {r.get("likely_later_week") or "unclassified"} | {reason.replace("|", " / ")} |')
    return "\n".join(lines) + "\n"


def build_checked_page(src: Path, n_dup_groups: int, n_dup_members: int) -> str:
    sd = src / "sources"
    out = ["---", 'title: "How this was checked"', "status: complete", "tags: [llm/provenance]", "---", "",
           "# How this was checked", "",
           "**Answer provenance:** worked answers are derived study aids written by working through each question; they are not official answer keys. "
           "`verified_by_code: true` on a solution means a numerical check was run; `false` means no such check is claimed. Where a scan and its "
           "extracted text disagree, the page shows an editorial correction next to the question.", ""]
    bv = sd / "exam-papers" / "bank-verify.txt"
    if bv.exists():
        out += ["## Question bank verification", "", "Output of the bank verifier over the four weekly banks:", "", "```text"]
        out += [ln.rstrip() for ln in bv.read_text(encoding="utf-8").splitlines() if ln.strip()]
        out += ["```", ""]
    go = sd / "gates-output.txt"
    if go.exists():
        txt = go.read_text(encoding="utf-8")
        i = txt.rfind("FINAL SUMMARY")
        if i >= 0:
            out += ["## Quality gates", "", "Final summary of the repository gates (links, topic checklists, deterministic plots, saved code blocks, "
                    "front matter, numeric provenance, JSON integrity, file sizes):", "", "```text"]
            out += [ln.rstrip() for ln in txt[i:].splitlines() if ln.strip()]
            out += ["```", ""]
    rr = sd / "exam-papers" / "routing-report.txt"
    if rr.exists():
        keep = [ln.rstrip() for ln in rr.read_text(encoding="utf-8").splitlines() if ln.startswith("CHECK ")]
        if keep:
            out += ["## Routing audit", "", "Each of the 488 question records in the 26 papers was routed to a Week 1 to 4 topic or archived with a reason. "
                    "The routing merge reported:", "", "```text"] + keep + ["```", ""]
    out += ["## Duplicate detection on the website", "",
            f"The **Remove duplicates** filter on the question banks hides repeats client-side only. A repeat is an *exact* duplicate: the same "
            f"normalised stem text, options, shared context and scan-image bytes. {n_dup_groups} such groups ({n_dup_members} occurrences) were found among "
            "the 396 routed occurrences (`scripts/dup_overrides.json`, rebuilt by `scripts/sync_content.py`). Nothing is deleted from the banks; "
            "the unfiltered view always lists every paper occurrence.", "",
            "## What is not published", "",
            "The course ebook (a third-party document) and its page images are not part of this site; notes cite ebook page numbers as text only. "
            "Course lecture material is not republished either.", ""]
    extension = sd / "weeks-5-8-verification.txt"
    if extension.exists():
        out += ["## Weeks 5–8 verification", "", "The source extension accounts for 488 academic occurrences across 26 papers: 156 belong to weeks 5, 7 and 8. One model-design question was previously in Week 2; the website moves it to Week 8 and publishes each occurrence once. Week 6 has no teaching.", "",
                "[[weeks-5-8-pyq-index|Open the extension revision hub]] · [[weeks-5-8-needs-review|Read answer qualifications]]", "", "```text", extension.read_text().strip(), "```", ""]
    return "\n".join(out)


# --------------------------------------------------------------------------- data + duplicates
def norm(s: str) -> str:
    return re.sub(r"\s+", " ", (s or "").lower()).strip()


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()[:16] if path.exists() else "missing"


def bank_segments(text: str, bank_dir: Path) -> dict[str, str]:
    """anchor id -> normalised visible question text (shared context + stem + options + image bytes)."""
    segs = re.split(r"^---\s*$", text, flags=re.M)
    out: dict[str, str] = {}
    for seg in segs:
        m = re.search(r'<a id="([^"]+)"></a>', seg)
        if not m:
            continue
        cut = seg.find("#### Worked answer")
        seg = seg[:cut] if cut >= 0 else seg
        lines = []
        for ln in seg.splitlines():
            s = ln.strip()
            if (s.startswith(("**Question ID:**", "**PDF pages:**", "**Type:**", "**Paper:**", "> Editorial correction", "#### ", "### "))
                    or s.startswith("<a id=")):
                continue
            lines.append(ln)
        t = "\n".join(lines)

        def img(mm: re.Match) -> str:
            p = (bank_dir / unquote(mm.group(2))).resolve()
            return f"IMG:{sha(p)}"
        t = re.sub(r"!\[([^\]]*)\]\(([^)\s]+)\)", img, t)
        t = re.sub(r"\*\*Figure \d+\.\*\*[^\n]*", "FIG", t)
        out[m.group(1)] = norm(t)
    return out


def build_data(src: Path, files: dict[str, Path], texts: dict[str, str]) -> tuple[list[dict], list[dict]]:
    ep = src / "sources" / "exam-papers"
    topics = json.loads((src / "sources" / "topics.json").read_text(encoding="utf-8"))["weeks"]
    routing = json.loads((ep / "routing.json").read_text(encoding="utf-8"))["records"]
    by_id = {r["id"]: r for r in routing}
    for r in json.loads((ep / "weeks-5-8-review.json").read_text())["records"]:
        if r["status"] == "included":
            by_id[r["id"]].update(week=r["week"], topic_ids=r["topic_ids"])
    routing = list(by_id.values())
    inv = {q["id"]: q for q in json.loads((ep / "question-inventory.json").read_text(encoding="utf-8"))["questions"]}
    corr: dict[str, list] = {}
    cpath = ep / "question-corrections.json"
    if cpath.exists():
        for c in json.loads(cpath.read_text(encoding="utf-8")).get("corrections", []):
            corr.setdefault(c["id"], []).append(json.dumps({k: v for k, v in c.items() if k != "id"}, sort_keys=True))

    tdata = {"weeks": {}}
    n_topics = 0
    for w in WEEKS:
        wk = topics[str(w)]
        tdata["weeks"][str(w)] = {"title": wk["title"], "topics": [{"id": t["id"], "name": t["name"]} for t in wk["topics"]]}
        n_topics += len(wk["topics"])
    assert n_topics == 47, f"expected 47 topics, got {n_topics}"

    routed = [r for r in routing if r.get("week") in WEEKS]
    counts = {w: sum(1 for r in routed if r["week"] == w) for w in WEEKS}
    assert counts == EXPECTED, f"routed counts {counts} != {EXPECTED}"
    valid = {t["id"] for w in tdata["weeks"].values() for t in w["topics"]}
    for r in routed:
        assert r["topic_ids"] and set(r["topic_ids"]) <= valid, r["id"]

    seg_by_id: dict[str, str] = {}
    for w in WEEKS:
        d = f"week-{w}/week-{w}-exam-questions.md"
        seg_by_id.update(bank_segments(texts[d], files[d].parent))
    missing = [r["id"] for r in routed if r["id"] not in seg_by_id]
    assert not missing, f"routed ids without a bank section: {missing[:5]}"
    assert len(seg_by_id) == sum(EXPECTED.values()), len(seg_by_id)

    groups: dict[str, list[str]] = {}
    for r in routed:
        q = inv[r["id"]]
        opts = [(o["label"], norm(re.sub(r"\*Label added for presentation\.\*", "", o["text"])), [sha(ep / i) for i in o.get("images", [])])
                for o in q.get("options", [])]
        key = hashlib.sha256(json.dumps([norm(q["stem_text"]), [sha(ep / i) for i in q.get("stem_images", [])], opts,
                                         sorted(corr.get(r["id"], [])), seg_by_id[r["id"]]], sort_keys=True).encode()).hexdigest()
        if len(norm(q["stem_text"])) < 12 and not q.get("stem_images"):
            continue  # too little text to call anything an exact duplicate
        groups.setdefault(key, []).append(r["id"])
    dups = [sorted(v) for v in groups.values() if len(v) > 1]
    dups.sort(key=lambda v: v[0])
    dup_json = {
        "generated_by": "scripts/sync_content.py",
        "criterion": ("exact duplicate: identical normalised stem text, options, shared context, correction notes and scan-image bytes "
                      "(inventory + routing + bank text). Used only to hide repeats client-side; no record is removed from any bank."),
        "groups": [{"anchors": v, "weeks": sorted({next(r["week"] for r in routed if r["id"] == a) for a in v})} for v in dups],
    }
    slim = [{"id": r["id"], "week": r["week"], "topic_ids": r["topic_ids"], "year": r["year"], "paper": r["paper"]} for r in routed]
    DATA.mkdir(exist_ok=True)
    (DATA / "topics.json").write_text(json.dumps(tdata, indent=1, ensure_ascii=False), encoding="utf-8")
    (DATA / "routing.json").write_text(json.dumps({"counts": counts, "records": slim}, indent=1), encoding="utf-8")
    (ROOT / "scripts" / "dup_overrides.json").write_text(json.dumps(dup_json, indent=1), encoding="utf-8")
    stats["dup_groups"] = len(dups)
    stats["dup_members"] = sum(len(v) for v in dups)
    stats["topics"] = n_topics
    stats["routed"] = len(routed)
    return slim, dups


# --------------------------------------------------------------------------- labs
def sync_labs(src: Path):
    if LABS.exists():
        shutil.rmtree(LABS)
    LABS.mkdir()
    for n in WEEKS:
        shutil.copy2(src / f"generate_week{n}_plots.py", LABS / f"generate_week{n}_plots.py")
        (LABS / f"week {n}" / "assets").mkdir(parents=True)
        (LABS / f"week {n}" / "assets" / ".gitkeep").write_text("")
        cb = LABS / f"week {n}" / "codeblocks"
        cb.mkdir(parents=True)
        for f in sorted((src / f"week {n}" / "codeblocks").iterdir()):
            if f.suffix in (".py", ".txt") and not any(x in f.name for x in ("make_solutions", "build_worked_answers")):
                shutil.copy2(f, cb / f.name)
    for name in ("pyproject.toml", "uv.lock", ".python-version"):
        if (src / name).exists():
            shutil.copy2(src / name, LABS / name)
    init = src / "src" / "llm" / "__init__.py"
    if init.exists():
        (LABS / "src" / "llm").mkdir(parents=True)
        shutil.copy2(init, LABS / "src" / "llm" / "__init__.py")
    stats["lab_files"] = sum(1 for p in LABS.rglob("*") if p.is_file())


# --------------------------------------------------------------------------- main
def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", default=str(DEFAULT_SRC))
    src = Path(ap.parse_args().source).resolve()
    if not (src / "week 1").is_dir():
        sys.exit(f"not an LLM vault: {src}")
    files = plan(src)
    texts = {d: p.read_text(encoding="utf-8") for d, p in files.items() if d.endswith(".md")}
    # Historical banks inherited a final question's paper-wide extraction
    # appendix. It is source evidence, not part of that question; leaving it
    # here also separates the worked answer from the question filter wrapper.
    for week in WEEKS:
        dest = f"week-{week}/week-{week}-exam-questions.md"
        texts[dest] = re.sub(r'(?ms)^## (?:Answer key|Extraction notes)\s*\n.*?(?=^#### Worked answer|\Z)', '', texts[dest])
    # Relocate the reviewed survey item without rewriting the historical vault.
    bank = "week-2/week-2-exam-questions.md"
    bank_fm, bank_body = split_fm(texts[bank])
    segments = re.split(r"(?m)^---[ \t]*$", bank_body)
    texts[bank] = bank_fm + "\n---\n".join(seg for seg in segments if f'<a id="{RECLASSIFIED_ID}"></a>' not in seg)
    old_target = "week-2-exam-questions#2025 T2 End Term FN, Q142"
    for dest in texts:
        texts[dest] = texts[dest].replace(old_target, "week-8-exam-questions#2025 T2 End Term FN, Q142")
    texts[bank] = re.sub(r'(?m)^\*\*Coverage:\*\*.*$', '**Coverage:** 64 routed paper occurrences. The model-design survey question 2025 T2 End Term FN Q142 is now classified in Week 8.', texts[bank])

    # Split the question index into the index proper and the archive page.
    head, archive_md = split_index(texts["exam-question-index.md"])
    head += ("## Remaining archived questions\n\nThe original Weeks 1–4 counts above are a historical snapshot. The model-design question 2025 T2 End Term FN Q142 now belongs to Week 8; use [[weeks-5-8-pyq-index]] and the topic browser for current routing. Uncovered records are listed with their routing reason on "
             "[[archive-later-weeks]]; each id links to the extracted paper.\n")
    texts["exam-question-index.md"] = head.replace(
        "**Navigation:** [[Knowledge-Map\\|Knowledge Map]] · [[exam-study-guide\\|Exam study guide]]",
        "**Navigation:** [[Knowledge-Map\\|Knowledge Map]] · [[exam-study-guide\\|Exam study guide]] · [[archive-later-weeks\\|Archive (later weeks)]] · [[how-this-was-checked\\|How this was checked]]")
    texts["Knowledge-Map.md"] = patch_knowledge_map(texts["Knowledge-Map.md"])

    slim, dups = build_data(src, files, texts)

    gen = {
        "archive-later-weeks.md": build_archive_page(src, archive_md, ""),
        "how-this-was-checked.md": build_checked_page(src, stats["dup_groups"], stats["dup_members"]),
    }
    linker = Linker(src, files, texts)
    for d, t in gen.items():
        linker.add_generated(d, title_of(t, d))

    if CONTENT.exists():
        shutil.rmtree(CONTENT)
    n_md = n_bin = 0
    for dest, path in sorted(files.items()):
        out = CONTENT / dest
        out.parent.mkdir(parents=True, exist_ok=True)
        if dest.endswith(".md"):
            fm, body = split_fm(texts[dest])
            body = linker.wikilinks(body, dest)
            body = linker.paths(body, dest, path)
            if dest.startswith(("week-5/", "week-7/", "week-8/")):
                body = "\n".join(line.rstrip() for line in body.splitlines()).rstrip() + "\n"
            out.write_text(fm + body, encoding="utf-8")
            n_md += 1
        else:
            shutil.copy2(path, out)
            n_bin += 1
    for dest, t in gen.items():
        fm, body = split_fm(t)
        (CONTENT / dest).write_text(fm + linker.paths(linker.wikilinks(body, dest), dest, src / dest), encoding="utf-8")
        n_md += 1

    # Bank question counts straight from the written banks.
    got = {}
    for w in WEEKS:
        t = (CONTENT / f"week-{w}/week-{w}-exam-questions.md").read_text(encoding="utf-8")
        got[w] = len(re.findall(r'<a id="da5004_[^"]+--q\d+"></a>', t))
    assert got == EXPECTED, f"bank sections {got} != {EXPECTED}"

    sync_labs(src)
    for sub in ("sources/ebook", "sources/ebook-discrepancies.md"):
        assert not (CONTENT / sub).exists()
    assert not list(CONTENT.rglob("*.pdf")), "no PDFs may be published"
    eli_n = len(list((CONTENT / "eli12").glob("*.md"))) if (CONTENT / "eli12").exists() else 0
    for w in sorted(set(warnings)):
        print("warning:", w)
    print(f"synced {n_md} Markdown pages + {n_bin} static files; ELI12 pages: {eli_n}; "
          f"wikilinks converted {linker.wiki_ok}, reduced to text {linker.wiki_plain}, left as-is {linker.wiki_left}; "
          f"paths rewritten {linker.paths_fixed}; ebook links dropped {linker.ebook_links_dropped}")
    print(f"banks {got} = {sum(got.values())} routed occurrences; topics {stats['topics']}; "
          f"duplicate groups {stats['dup_groups']} ({stats['dup_members']} occurrences); archive ids {stats['archive_ids']}; lab files {stats['lab_files']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
