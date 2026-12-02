---
title: "WordPiece Scoring"
tags: [llm/concept, llm/tokenization, llm/week-05]
---

# WordPiece Scoring

**Formal definition.** WordPiece constructs a subword vocabulary by merging adjacent units according to a likelihood-ratio style score rather than BPE's raw weighted pair frequency. In the common simplified course formula, $S(a,b)=c(a,b)/(c(a)c(b))$, where $c(a,b)$ is the joint adjacent-pair count and $c(a),c(b)$ are the component counts. Dividing by the marginals rewards association beyond what the pieces' individual prevalence predicts; this resembles pointwise mutual information, though exact estimators and normalization vary by implementation. The selected merge changes the segmentation and therefore the counts used by later steps. WordPiece commonly marks continuation pieces with `##`, as in `play`, `##ing`; this is a decoding convention, not part of the scoring formula.

**Why it matters here:** A numerical question can deliberately make the most frequent pair differ from the highest scoring pair. Showing the numerator, both marginals, and each candidate score prevents confusing WordPiece with BPE.

**Appears in:** [Week 5 Notes](../../week-5/week-5-notes.md) · [Week 5 Exam Notes](../../week-5/week-5-exam-focused-notes.md)

## Related

- [Byte-Pair Encoding](w5-byte-pair-encoding.md)
- [Unigram Language-Model Tokenization](w5-unigram-tokenization.md)
