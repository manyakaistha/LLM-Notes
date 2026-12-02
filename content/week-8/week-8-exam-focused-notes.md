---
title: "Week 8 — Exam Revision"
week: 8
status: complete
map: "[[Knowledge-Map]]"
parent: "[[week-8-notes]]"
tags: [llm/week-08, llm/revision]
---

# Week 8 — Exam Revision

**Navigation:** [Derivations](week-8-notes.md) · [Historical questions](week-8-exam-questions.md) · [All weeks 5–8 PYQs](../weeks-5-8-pyq-index.md)

## What to remember

| Trigger | Answer or decision rule |
| :--- | :--- |
| Three data axes | Scale, quality, diversity |
| GPT-3 | Causal decoder; learned absolute positions; mixed pre-training corpus |
| MoE | Total parameters differ from active parameters per token |
| WARC | Archived web responses and payloads |
| WAT | Derived metadata and links |
| WET | Extracted plain text; still needs cleaning |
| CCNet head/middle/tail | Perplexity-based quality buckets, not page positions |
| C4 | English web cleaning with heuristic filters and deduplication |
| RefinedWeb | Carefully filtered web-only corpus; approximate plus exact dedup |
| Sangraha | Multilingual, with Indian-language web/OCR/ASR sources |
| Exact dedup | Equality under a stated normalisation |
| MinHash/LSH | Approximate shingle resemblance and candidate generation |
| PII removal | Redaction/removal of personal identifiers; regex alone is incomplete |
| Held-out contamination | Must check overlap across splits explicitly |

## Formula sheet

Kaplan's joint fitted surface:

$$L(N,D)=\left[(N_c/N)^{\alpha_N/\alpha_D}+D_c/D\right]^{\alpha_D},$$

$$N_c=8.8\times10^{13},\ D_c=5.4\times10^{13},\ \alpha_N=0.076,\ \alpha_D=0.095.$$

**Read the question's formula first.** Some PYQs explicitly supply an **additive** expression $L=A+B$ with different constants. Solve that stated expression; do not replace it with the joint fit above. If $A=2B$ and $N,D$ both double under the additive form,

$$\frac{L(2N,2D)}{L(N,D)}=\frac{2\cdot2^{-\alpha_N}+2^{-\alpha_D}}{3}.$$

For dense training, $C\approx6ND$ FLOPs. $N$ denotes parameter count, not layer count. Four times compute permits approximately twice parameters and twice processed tokens under balanced square-root scaling. This is a fitted allocation rule, not a guarantee for arbitrary architectures.

$$D_{processed}=\text{steps}\times\text{sequences/batch}\times\text{tokens/sequence},\qquad e_s=w_sD_{processed}/D_s.$$

Check packing, padding and gradient accumulation when a real run differs from the simplified problem. Do not multiply both data size and steps again if they describe the same token exposure.

For successive removal rates $r_1,r_2,r_3$,

$$\text{retained fraction}=(1-r_1)(1-r_2)(1-r_3).$$

Removing 50%, then 24% of the remainder, then 12% of the remainder retains $0.5\times0.76\times0.88=0.3344$, or **33.44%**. Adding the percentages is incorrect.

## Traps and qualified answers

- A small repeated dataset can lower training loss while harming generalisation. A large undertrained model at fixed compute has a different failure mechanism; do not conflate the two.
- Duplicates can increase memorisation and contamination; removing them does not guarantee every downstream metric improves.
- Bad-word filtering, language identification, deduplication and quality scoring serve different purposes.
- Tokenisation is part of converting cleaned text into model inputs; it is not itself a toxicity or quality detector.
- A corpus source name does not establish its exact release size. Specify version, tokenizer and units.
- “Most efficient filter order” needs per-stage cost and selectivity. Prefer cheap selective filters early, but the best order is not universal.
- A single-answer C4 question may conflict with filters that also reject other listed options. Read the bank's ambiguity note; do not memorise a disputed key as a general rule.
- Scaling laws predict loss in the fitted distribution/regime; they do not establish arbitrary out-of-distribution performance.

## Closed-book checks

1. A 1M-step run with batch 2048 and length 512 processes **1048.576B** tokens: $10^6\cdot2048\cdot512/10^9$.
2. A 20B-token corpus sampled for 100B tokens sees **5 effective epochs**.
3. At fixed $6ND$, doubling $N$ allows **half as many processed tokens**.
4. For shingles with intersection size 4 and union size 6, Jaccard similarity is **2/3**.
5. WET is **plain text**, WAT is **metadata**, WARC retains **web payloads**.

Full derivations, executable output, source boundaries and literature are in [Week 8 — LLM Landscape, Scaling Laws and Training Data](week-8-notes.md).
