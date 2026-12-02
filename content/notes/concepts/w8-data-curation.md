---
title: "Training Data Curation"
map: "[[Knowledge-Map]]"
tags: [llm/data, llm/week-08]
---

# Training Data Curation

**Formal definition.** Training data curation constructs the distribution from which a model learns. It combines source selection, text extraction, language identification, quality filtering, content policy, personal-information handling, deduplication and evaluation decontamination. These operations change coverage and relative frequency as well as corpus size. A quality score is conditional on a chosen reference or rule set; it is not an objective universal measure of usefulness. Exact document deduplication tests equality after a stated normalisation. Approximate methods compare features such as token-shingle sets; MinHash estimates Jaccard resemblance and LSH produces candidate pairs. Neither guarantees semantic duplicate detection. Exact substring methods can find copied spans inside otherwise different documents. Removing duplicates within training data does not establish that held-out evaluations are uncontaminated.

**Why it matters here:** repeated passages alter effective sampling weights and can encourage memorisation. For source weight $w_s$, run-token budget $D$ and source size $D_s$, expected effective epochs are $w_sD/D_s$. Corpus scale, quality and diversity must be considered jointly, with tokenizer and version recorded for numerical comparisons.

**Appears in:** [Week 8 — LLM Landscape, Scaling Laws and Training Data](../../week-8/week-8-notes.md) · [Week 8 — Exam Revision](../../week-8/week-8-exam-focused-notes.md) · [Week 8 — Source-linked PYQ Bank](../../week-8/week-8-exam-questions.md).

## Related

[Scaling Laws for Language Models](w8-scaling-laws.md) · [Byte-Pair Encoding](w5-byte-pair-encoding.md) · [Perplexity](perplexity.md).
