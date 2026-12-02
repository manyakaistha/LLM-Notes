---
title: "Unigram Language-Model Tokenization"
tags: [llm/concept, llm/tokenization, llm/week-05]
---

# Unigram Language-Model Tokenization

**Formal definition.** Unigram tokenization assigns each candidate vocabulary piece $v$ a probability $p(v)$ and scores a segmentation $x=(v_1,\ldots,v_k)$ of string $X$ by $\log P(x)=\sum_i\log p(v_i)$. The chosen segmentation maximizes this additive score across all valid segmentations. Dynamic programming (Viterbi) stores the best score for every input prefix and a predecessor pointer, then backtracks from the full string. Training commonly begins from an oversized candidate vocabulary, estimates piece probabilities from corpus segmentations, and prunes pieces whose removal harms corpus likelihood least, repeating until a target size is reached. The method therefore differs from BPE and WordPiece, which grow a vocabulary through iterative pair merges. SentencePiece is a toolkit capable of Unigram or BPE; it is not itself synonymous with the Unigram algorithm.

**Why it matters here:** It provides a principled comparison among competing cuts and supports raw-stream tokenization where whitespace or language-specific pre-tokenization is unsuitable.

**Appears in:** [Week 5 Notes](../../week-5/week-5-notes.md) · [Week 5 Exam Notes](../../week-5/week-5-exam-focused-notes.md) · [Week 5 ELI12](../../eli12/week-5-eli12.md)

## Related

- [Byte-Pair Encoding](w5-byte-pair-encoding.md)
- [WordPiece Scoring](w5-wordpiece-scoring.md)
