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
    assert (SITE / 'quiz-2-priority-sets.html').is_file()
    for week,count in ((5,24),(7,20),(8,22)):
        soup=page(f'week-{week}/week-{week}-quiz-2-essential-pyqs.html')
        article=soup.select_one('article')
        anchors=[a for a in article.find_all('a',id=True) if re.fullmatch(r'da5004_\d{4}T\d_Q2_NA--q\d+',a['id'])]
        assert len(anchors)==count and len({a['id'] for a in anchors})==count,(week,len(anchors))
        assert len([h for h in article.find_all('h4') if h.get_text(strip=True)=='Worked answer'])==count
        bank=page(f'week-{week}/week-{week}-exam-questions.html')
        for anchor in anchors:
            original=bank.find(id=anchor['id'])
            assert original,anchor['id']
            qitem=original.find_parent(class_='qitem')
            assert qitem and qitem.find('h4',string='Worked answer'),anchor['id']
            # Each selected entry retains every original scan and shared passage.
            srcs={img.get('src') for img in qitem.find_all('img')}
            cursor=anchor.parent
            section=[]
            while cursor and getattr(cursor,'name',None)!='hr':
                section.append(str(cursor));cursor=cursor.find_next_sibling()
            excerpt=BeautifulSoup(''.join(section),'html.parser')
            assert srcs <= {img.get('src') for img in excerpt.find_all('img')},anchor['id']
            if 'Shared passage' in qitem.get_text():
                assert 'Shared passage' in excerpt.get_text(),anchor['id']
    print("PASS: 396 unique published occurrences + 92 archived = 488; all seven taught weeks, 47 topics, new guides, filters, search and scan-backed corrections present; Week 6 and course PDFs absent.")
    print('PASS: Quiz 2 practice pages contain 24, 20 and 22 unique Quiz 2 PYQs, each with a worked answer and its original scans and shared passage.')


if __name__ == "__main__":
    main()
