# /// script
# requires-python = ">=3.10"
# dependencies = ["beautifulsoup4>=4.12", "pyyaml>=6"]
# ///
"""Check the actual built pages and routing, not a second rendering of a fixture."""
from collections import Counter
import json
from pathlib import Path
import re

from bs4 import BeautifulSoup
import yaml

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "_site"
EXPECTED = {1: 73, 2: 64, 3: 36, 4: 67, 5: 70, 7: 49, 8: 37}
RECLASSIFIED = "da5004_2025T2_ET_FN--q142"


def page(rel):
    return BeautifulSoup((SITE / rel).read_text(), "html.parser")


def main():
    routing = json.loads((ROOT / "data/routing.json").read_text())["records"]
    assert len(routing) == len({r["id"] for r in routing}) == 396
    assert Counter(r["week"] for r in routing) == EXPECTED
    assert not (SITE / "week-6").exists()
    all_ids = []
    for week, count in EXPECTED.items():
        rel = f"week-{week}/week-{week}-exam-questions"
        soup = page(rel + ".html")
        items = soup.select(".qitem")
        assert len(items) == count, (week, len(items), count)
        wanted = {r["id"] for r in routing if r["week"] == week}
        assert {i["data-qid"] for i in items} == wanted
        all_ids.extend(i["data-qid"] for i in items)
        assert soup.select_one("#qf-topic") and soup.select_one("#qf-year")
        assert all(i.find("h3") and "Worked answer" in i.get_text() for i in items)
        assert not any(h.get_text(strip=True) == "Answer key" for h in soup.select("article > h2"))
        text = (ROOT / "content" / (rel + ".md")).read_text()
        frontmatter = re.match(r"\A---\s*\n(.*?)\n---\s*\n", text, re.S)
        assert frontmatter and yaml.safe_load(frontmatter[1])["week"] == week
    assert len(all_ids) == len(set(all_ids)) == 396
    assert not page("week-2/week-2-exam-questions.html").find(id=RECLASSIFIED)
    assert page("week-8/week-8-exam-questions.html").find(id=RECLASSIFIED)
    topics = json.loads((ROOT / "data/topics.json").read_text())["weeks"]
    assert sum(len(w["topics"]) for w in topics.values()) == 47
    topic_page = page("past-paper-topics.html")
    topic_links = {a["data-qid"] for a in topic_page.select("a[data-qid]")}
    assert topic_links == set(all_ids)
    archive = page("archive-later-weeks.html")
    archive_ids = set(re.findall(r"da5004_\w+--q\d+", archive.select_one("article").get_text()))
    assert len(archive_ids) == 92 and not (archive_ids & set(all_ids))
    assert len(archive_ids | set(all_ids)) == 488
    for week in (5, 7, 8):
        for kind in ("notes", "exam-focused-notes", "exam-questions"):
            assert (SITE / f"week-{week}/week-{week}-{kind}.html").is_file()
        assert (SITE / f"eli12/week-{week}-eli12.html").is_file()
    t5 = page("week-7/week-7-exam-questions.html").find(id="da5004_2025T3_Q2_NA--q122").find_parent(class_="qitem")
    assert "Assuming a T5-style Span Corruption" in t5.get_text()
    assert "<X>" in t5.get_text() and "<Y>" in t5.get_text()
    wordpiece = page("week-5/week-5-exam-questions.html").find(id="da5004_2025T3_Q2_NA--q107").find_parent(class_="qitem")
    assert "omitted i, n and g" in wordpiece.get_text() and wordpiece.find("img")
    assert not list((ROOT / "content").rglob("*.pdf"))
    assert not (ROOT / "content/sources/ebook").exists()
    assert (SITE / "weeks-5-8-needs-review.html").is_file()
    search = json.loads((SITE / "search.json").read_text())
    assert all(any(f"week-{w}/week-{w}-notes.html" in str(item) for item in search) for w in (5, 7, 8))
    print("PASS: 396 unique published occurrences + 92 archived = 488; all seven taught weeks, 47 topics, new guides, filters, search and scan-backed corrections present; Week 6 and course PDFs absent.")


if __name__ == "__main__":
    main()
