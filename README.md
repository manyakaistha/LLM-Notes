# Large Language Models: Notes & Past Papers

Notes and past-year questions for weeks 1 to 5, 7 and 8 of the **DA5004** paper series on Large Language Models. Week 6 has no taught content. The searchable website includes an **Ask AI** button on every page.

Read the [published site](https://manyakaistha.github.io/LLM-Notes/) or open the [weeks 5 to 8 revision hub](https://manyakaistha.github.io/LLM-Notes/weeks-5-8-pyq-index.html). This repository contains the site generator and its synced study content.

## What is inside

| Part | Where | Contents |
| :-- | :-- | :-- |
| ELI12 notes | `content/eli12/` | Plain-language versions of the weeks, when present in the source vault at sync time |
| Weekly notes | `content/week-N/week-N-notes.md` | Seven taught weeks with theory, derivations, figures, and executable examples |
| Exam-focused guides | `content/week-N/week-N-exam-focused-notes.md` | Route through each week, weighted by what the papers test |
| Past-paper banks | `content/week-N/week-N-exam-questions.md` | 396 unique paper occurrences from 26 papers. W1: 73, W2: 64, W3: 36, W4: 67, W5: 70, W7: 49, W8: 37 |
| Past-paper topics | `past-paper-topics.html` (generated) | All 47 syllabus topics with question links and filters for topic, year, and duplicates |
| Study route and index | `content/exam-study-guide.md`, `content/exam-question-index.md` | Topics ranked by frequency and marks; paper-by-week counts |
| Revision hub | `content/weeks-5-8-pyq-index.md` | Notes, revision sheets, plain-language guides, and 156 occurrences for weeks 5, 7 and 8 |
| Answer qualifications | `content/weeks-5-8-needs-review.md` | 38 qualified or disputed answers and one question with an unclassifiable truncated stem |
| Archive | `content/archive-later-weeks.md` | The 92 remaining occurrences with routing reasons and source links |
| Concept notes | `content/notes/concepts/` | 33 definitions linking the weeks |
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
uv run scripts/check_extension.py               # checks counts, corrected routing, new guides and source evidence
uv run --no-project python -m http.server 8765 --directory _site
```

Pass your vault path with `uv run scripts/sync_content.py --source /path/to/Notes/LLM`. The sync converts Obsidian links, copies figures and exam scans, and checks the question counts. The course ebook and its page images are never copied. The builder checks all 396 bank sections and their topic links.

The reviewed extension moves `da5004_2025T2_ET_FN--q142`, a model-design survey question, from week 2 to week 8. The website publishes it once and redirects existing references to its corrected week. The source vault's original weeks 1 to 4 routing remains a historical snapshot.

GitHub Actions runs the build and checks on pushes to `main`, then publishes to GitHub Pages. MathJax renders the mathematical notation.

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
.github/workflows/  GitHub Pages build, checks and deployment
```
