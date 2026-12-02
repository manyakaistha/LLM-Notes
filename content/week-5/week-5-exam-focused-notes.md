---
title: "Week 5: Tokenization Exam-Focused Notes"
week: 5
status: complete
date: 2026-12-02
prev: "[[week-5-notes|Week 5 Notes]]"
map: "[[Knowledge-Map]]"
tags: [llm/week-05, llm/tokenization, llm/exam]
concepts: ["[[w5-byte-pair-encoding]]", "[[w5-wordpiece-scoring]]", "[[w5-unigram-tokenization]]"]
---

# Week 5 Exam-Focused Notes

**Core distinction:** BPE merges by weighted frequency; WordPiece merges by likelihood-ratio association; Unigram LM prunes a large vocabulary and decodes by maximum summed log probability.

## Essential formulas

$$c(a,b)=\sum_w f(w)\,\#(a,b\text{ adjacent in }w),\qquad \text{BPE chooses }\arg\max_{a,b}c(a,b).$$
$$S_{WP}(a,b)=\frac{c(a,b)}{c(a)c(b)}.$$
$$\log P(v_1,\ldots,v_k)=\sum_i\log p(v_i),\qquad x^*=\arg\max_{x\in\mathcal{S}(X)}\sum_i\log p(v_i).$$
$$D[j]=\max_{v\text{ ending at }j}\left(D[j-|v|]+\log p(v)\right),\quad D[0]=0.$$

## Trace checklist

1. Preserve word frequencies and append boundary symbols when the setup requires them.
2. Count every adjacent pair weighted by its word frequency.
3. List all equal maxima. State the tie convention; subsequent steps depend on it.
4. Merge non-overlapping adjacent instances and recompute pair counts.
5. At inference, apply the learned rank/order; do not retrain counts on the test word.

## Quick comparison

| Prompt cue | Answer |
|---|---|
| Most frequent adjacent pair | BPE |
| Divide joint pair count by product of marginal counts | WordPiece score |
| `##ing` continuation marker | WordPiece convention |
| Word-end marker `</w>` | Common BPE teaching convention |
| Large initial vocabulary, then remove weak pieces | Unigram LM training direction |
| Maximize sum of piece log probabilities | Unigram segmentation / Viterbi |
| Whitespace treated as a symbol; raw stream | SentencePiece capability |

## Worked micro-examples

**BPE tie:** For `the cat sat on the mat` with character representation plus `</w>`, `(a,t)` and `(t,</w>)` each occur three times. Frequency alone does not select a unique first merge. Give the tie policy.

**WordPiece:** Pair A has joint count 4 and marginals 4,4, so score $4/16=0.25$. Pair B has joint count 7 and marginals 10,20, so $7/200=0.035$. Frequency favors B; this score favors A.

**Unigram:** If `b,a,d` have log probabilities $-3,-2,-3$, their path scores $-8$. If `bad` has log probability $-7$, the single token wins because $-7>-8$.

**Vocabulary parameter effect:** An embedding table of size $|V|\times d$ contains $|V|d$ parameters. For $|V|=50{,}000$ and $d=4{,}096$, the table has $204{,}800{,}000$ parameters. Weight tying shares this table with the output projection; it does not halve the embedding table itself.

## Exam traps

- A token can be OOV for character-level fallback if a character was unseen; byte coverage changes this.
- More pieces do not automatically imply lower Unigram likelihood; use the provided probabilities.
- SentencePiece is a library supporting BPE and Unigram, not a synonym for one algorithm.
- Vocabulary growth reduces sequence length but raises embedding/output costs; no universal best size.
- Classic BPE/WordPiece pre-tokenization and byte-level BPE are not identical pipelines.

**Scope note:** This sheet summarizes ebook pages 60–70 (Week 5 only). For derivations and citations, see [full notes](week-5-notes.md).
