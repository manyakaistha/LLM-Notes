---
title: "ELI12 start: the LLM track in plain language"
tags:
  - llm/eli12
  - llm/start
map: "[[Knowledge-Map]]"
---

# ELI12 start: the LLM track in plain language

**ELI12 = "explain it like I'm 12."** Each ELI12 note retells one week with everyday pictures and explains every symbol before using it. These notes are a companion to the full notes, not a replacement. Exam wording lives in the exam-focused guides and the past-paper banks, and where the two differ, use the exam wording.

> [!TIP]
> **Suggested route.** For each week: read the ELI12 note, then the full notes, then the exam-focused guide, then try the past-paper questions.

## Weekly guides

| Week | Plain-language note | One-line big idea | Full notes |
| :-- | :-- | :-- | :-- |
| 1 | [Week 1 in plain language](week-1-eli12.md) | Attention lets the writer look back at every source word instead of one squeezed summary. | [Week 1: From Sequence Models to Transformer Encoders](../week-1/week-1-notes.md) |
| 2 | [Week 2 in plain language](week-2-eli12.md) | A decoder writing word $t$ may use the source and its own earlier words, never future words. | [Week 2: Transformer Decoding, Position, Normalization, and Training](../week-2/week-2-notes.md) |
| 3 | [Week 3 in plain language](week-3-eli12.md) | A language model gives a probability to every possible next word; GPT-1 pre-trains, then fine-tunes. | [Week 3: Language Modelling, GPT-1, and Transfer](../week-3/week-3-notes.md) |
| 4 | [Week 4 in plain language](week-4-eli12.md) | A decoding rule turns next-word probabilities into text, and BERT learns by filling blanks. | [Week 4: Decoding Strategies and Bidirectional Language Representation](../week-4/week-4-notes.md) |
| 5 | [Week 5 in plain language](week-5-eli12.md) | Tokenizers balance vocabulary size and sequence length using learned subword pieces. | [Week 5: Subword Tokenization and Vocabulary Learning](../week-5/week-5-notes.md) |
| 7 | [Week 7 in plain language](week-7-eli12.md) | GPT-2 continues text; BART and T5 reconstruct different targets from corrupted inputs. | [Week 7: BART, GPT-2 and T5](../week-7/week-7-notes.md) |
| 8 | [Week 8 in plain language](week-8-eli12.md) | Model capacity, training exposure and data quality must be considered together. | [Week 8 — LLM Landscape, Scaling Laws and Training Data](../week-8/week-8-notes.md) |

Week 6 has no taught content. Use [LLM Weeks 5–8 — PYQ Index](../weeks-5-8-pyq-index.md) to find the new revision guides and topic-classified questions.

## Suggested reading order

1. Start with [Week 1 in plain language: from one squeezed summary to attention and the Transformer encoder](week-1-eli12.md) and work upward. Each week builds on the one before.
2. For Week 1: [Week 1: From Sequence Models to Transformer Encoders](../week-1/week-1-notes.md), then [Week 1: Attention and Encoder Exam Guide](../week-1/week-1-exam-focused-notes.md), then [Week 1: LLM Exam Questions and Worked Answers](../week-1/week-1-exam-questions.md).
3. Repeat the same sequence for Weeks 2, 3, 4, 5, 7 and 8 using the matching files.
4. Return to the [LLM Knowledge Map](../Knowledge-Map.md) whenever a concept link is unfamiliar.

> [!NOTE]
> **What these notes are not.** Worked answers in the banks are derived study aids, not official answer keys. The ELI12 notes simplify the language, not the facts.
