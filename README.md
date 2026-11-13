# Large Language Models: Notes & Past Papers

Notes and past-year questions for Weeks 1 to 4 of the **DA5004** paper series on Large Language Models (IIT Madras BS Degree), published as a searchable static website with an **Ask AI** button on every page. Questions from later weeks are archived, not solved.

This repository holds the site generator and a synced copy of the study content. It has not been published yet; no GitHub repository, Pages deployment or public URL exists for it.

## What is inside

| Part | Where | Contents |
| :-- | :-- | :-- |
| ELI12 notes | `content/eli12/` | Plain-language versions of the weeks, when present in the source vault at sync time |
| Weekly notes | `content/week-N/week-N-notes.md` | Weeks 1 to 4: theory, derivations, figures, runnable code with recorded outputs |
| Exam-focused guides | `content/week-N/week-N-exam-focused-notes.md` | Route through each week, weighted by what the papers test |
| Past-paper banks | `content/week-N/week-N-exam-questions.md` | 241 routed paper occurrences (W1 73, W2 65, W3 36, W4 67) from 26 papers, each with the scanned stem and a worked answer |
| Past-paper topics | `past-paper-topics.html` (generated) | All 31 topics from `topics.json`, every routed occurrence under its topic, filters by topic, year and duplicates; topics no paper asked directly are listed as *no direct question* |
| Study route and index | `content/exam-study-guide.md`, `content/exam-question-index.md` | Topics ranked by frequency and marks; paper-by-week counts |
| Archive | `content/archive-later-weeks.md` | The 247 records that belong to later weeks, with routing reasons and links to the extracted papers |
| Concept notes | `content/notes/concepts/` | 28 short atomic definitions linking the weeks |
| Paper extractions | `content/sources/exam-papers/` | Text extraction of each of the 26 papers and its question scans |
| Provenance | `content/how-this-was-checked.md` | Verifier and gate output, routing audit, duplicate-detection method |
| Lab code | `labs/` | `generate_weekN_plots.py` and `week N/codeblocks/*.py` with recorded outputs, run with `uv` |

Worked answers are **derived study aids, not official answer keys**. Where a scan and its extracted text disagreed, the page says so next to the question. The course ebook is a third-party document: it is not copied here, and notes cite its page numbers as text only.

## Filters on the question banks

Each bank page has Topic, Year and **Remove duplicates** filters (state is kept in the URL). The topic list always contains every topic of that week; topics without a routed question are labelled *no direct question*. "Duplicate" means an exact repeat: identical normalised stem, options, shared context, correction notes and scan bytes. `scripts/dup_overrides.json` (rebuilt by the sync script) lists those groups; the filter only hides repeats in the browser and nothing is removed from the banks.

## Ask AI

Every page has an **Ask AI** stamp (bottom right) and a small button beside each heading. Select text first to ask about just that passage. The helper only builds a study prompt in your browser and opens ChatGPT, Claude or Grok with it prefilled, or copies it. No API calls are made and nothing is sent anywhere until you choose a provider.

## Rebuild from the study vault

```bash
uv run scripts/sync_content.py                  # rebuilds content/, data/, labs/ and scripts/dup_overrides.json from the vault
uv run scripts/build_site.py --output _site     # builds, then fails on any broken link or anchor
uv run scripts/check_render.py                  # flags leftover Markdown or TeX syntax
uv run scripts/check_links.py _site             # independent crawl of the built HTML
uv run --no-project python -m http.server 8765 --directory _site
```

`sync_content.py` reads `Notes/LLM` (override with `--source`). It maps the vault's `week N` directories to `content/week-N/`, converts Obsidian wikilinks (including `\|` inside tables and links into banks by question id `da5004_<paper>--q<n>`) to relative Markdown links, copies the study figures and the exam-paper scans (never the ebook), and asserts the routed counts (73, 65, 36, 67), 31 topics and 241 bank sections. `build_site.py` asserts the same counts again and that the topics page lists every routed occurrence.

GitHub Actions (`.github/workflows/pages.yml`) is included and runs the three checks, then publishes to GitHub Pages; it only takes effect once the repository is pushed. Math is rendered with MathJax from jsDelivr.

## Re-run the labs

The notes quote commands such as `uv run python 'week 4/codeblocks/01_decoding.py'`; `labs/` mirrors the vault layout so they work from inside it.

```bash
cd labs
uv run python generate_week1_plots.py
uv run python 'week 1/codeblocks/01_attention_from_scratch.py'
```

The environment installs PyTorch (CPU) as pinned in `labs/uv.lock`.

## Layout

```text
content/            Markdown sources, figures and paper scans (the site mirrors this tree); generated by sync_content.py
data/               topics.json and routing.json used by the builder (generated)
labs/               Runnable code behind the notes
scripts/            Sync, site builder, link/render checkers, dup_overrides.json
site-assets/        CSS and JavaScript (themes, hero animation, search, question filters, Ask AI)
.github/workflows/  GitHub Pages deployment (unused until pushed)
```
