---
title: "Byte-Pair Encoding"
tags: [llm/concept, llm/tokenization, llm/week-05]
---

# Byte-Pair Encoding

**Formal definition.** Byte-Pair Encoding (BPE) is a data-driven subword vocabulary construction procedure that begins with a base symbol inventory and repeatedly replaces the most frequent adjacent symbol pair with a new symbol. Given word types $w$ with corpus frequencies $f(w)$, each pair count is weighted by every occurrence in the corpus: $c(a,b)=\sum_w f(w)\#(a,b\text{ in }w)$. A merge is applied to the corpus representation, counts are recomputed, and the selected pair is appended to the vocabulary with a rank. At inference, the learned ranks determine available merges; frequencies are not recomputed from the test input. The boundary representation and base alphabet are tokenizer-specific. Character-based BPE can lack coverage for unseen characters; byte-level BPE operates on bytes and extends coverage to valid UTF-8 text.

**Why it matters here:** BPE is the clearest example of balancing vocabulary size against sequence length, and its weighted counts, tie handling, and learned merge ranks are frequent sources of incorrect hand traces.

![Vocabulary learning objectives](../../week-5/assets/02_tokenizer_objectives.png)

**Figure 1.** *BPE selects a maximum-frequency pair, unlike WordPiece's association score and Unigram's likelihood-based pruning.*

**Appears in:** [Week 5 Notes](../../week-5/week-5-notes.md) · [Week 5 Exam Notes](../../week-5/week-5-exam-focused-notes.md)

## Related

- [WordPiece Scoring](w5-wordpiece-scoring.md)
- [Unigram Language-Model Tokenization](w5-unigram-tokenization.md)
