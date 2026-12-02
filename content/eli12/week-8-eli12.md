---
title: "Week 8 — Models Need Capacity and Good Reading Material"
week: 8
status: complete
parent: "[[week-8-notes]]"
map: "[[Knowledge-Map]]"
tags: [llm/week-08, llm/intuition]
---

# Week 8 — Models Need Capacity and Good Reading Material

**Navigation:** [Full mathematics](../week-8/week-8-notes.md) · [Revision](../week-8/week-8-exam-focused-notes.md) · [Practice](../week-8/week-8-exam-questions.md)

## Capacity, reading and budget

Think of a model as a student with a notebook. The number of parameters describes the notebook's adjustable capacity. The training tokens describe how much reading the student processes. An enormous notebook with very little reading can be poorly trained; a tiny notebook may not capture everything in a huge library. The analogy concerns capacity and exposure, not a claim that neural networks learn like people.

Training both a larger model and more tokens costs more. The rough dense-model rule is $C\approx6ND$: double notebook capacity and double reading, and the estimated work becomes four times larger. With a fixed budget, you must balance the two. Scaling laws are fitted predictions of average next-token loss; they do not promise that a model tells the truth or solves every problem.

## A library needs more than many books

Three questions matter: **how much text**, **how useful and clean it is**, and **how many different subjects and languages it covers**. A million copies of one page are not a million different lessons. A carefully selected library can still overlook a language or field.

Common Crawl is a huge web archive. WARC resembles the saved web package, including original web content and headers. WAT resembles a catalogue of metadata and links. WET resembles extracted text. Extracting the words does not automatically remove adverts, errors, personal information or copied pages.

## Cleaning and its mistakes

A pipeline identifies languages, removes low-quality material, applies content rules, redacts personal information and removes duplicates. Each stage can make mistakes. A filter that likes encyclopedia-style English may reject useful informal language. A rule that removes curly brackets may throw away source code that a coding model needs.

CCNet's “head, middle and tail” mean groups ranked by language-model perplexity. They do **not** mean the top, centre and bottom of a webpage. Lower perplexity means the reference model finds the text more familiar; familiar does not mean universally better.

## Copies and almost-copies

Exact deduplication catches text equal under a chosen normalisation. Approximate matching can catch a lightly changed copy by comparing small overlapping groups of words, called shingles. If four shingles are shared and there are six different shingles altogether, similarity is $4/6=2/3$.

MinHash estimates this kind of overlap; LSH helps find likely matching pairs without comparing every possible pair. They can miss copies or flag unrelated texts with similar templates. Similar wording is not the same as identical meaning.

A repeated training passage can be memorised. If the same passage also appears in the test set, the test can reward remembering rather than generalising. Removing training duplicates and checking training–test overlap are related but separate checks.

## Mixing the library

Suppose half the reading budget comes from web text, 30% from books and 20% from code. These are sampling weights. If the book collection is small, its pages will be read repeatedly. A 100-token book collection sampled for 300 tokens sees three effective passes. Repetition changes exposure, not the number of different pages available.

The practical lesson is to choose model size, reading amount and reading distribution together. Use the equations in [Week 8 — LLM Landscape, Scaling Laws and Training Data](../week-8/week-8-notes.md) for calculations and the historical questions in [Week 8 — Source-linked PYQ Bank](../week-8/week-8-exam-questions.md) to practise distinguishing these ideas.
