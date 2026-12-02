---
title: "LLM Weeks 5–8 — Evidence and Answer Review Ledger"
map: "[[Knowledge-Map]]"
tags: [llm/pyq, llm/review]
---

# LLM Weeks 5–8 — Evidence and Answer Review Ledger

**Navigation:** [LLM Weeks 5–8 — PYQ Index](weeks-5-8-pyq-index.md)

Topic uncertainty and answer uncertainty are separate. Included questions remain available even when a source key or prompt is ambiguous.

## Unresolved topic

- `da5004_2025T3_Q1_NA--q192` — Question stem is truncated in the source; topic cannot be determined.. [Source](sources/exam-papers/da5004_2025T3_Q1_NA.md#q192)

## Worked-answer qualifications (38)

- [2024T1_Q2_NA Q137](week-5/week-5-exam-questions.md#da5004_2024T1_Q2_NA--q137) — The marked answer conflicts with the stated model interface: Team A's vocabulary has no IDs/embedding rows for Team B's added merge tokens. The question omits how embeddings are extended or remapped.
- [2024T3_ET_AN Q186](week-5/week-5-exam-questions.md#da5004_2024T3_ET_AN--q186) — The listed candidate (o,b) never occurs in the corpus, so its standard WordPiece score is zero and is lower than the positive score of (e,&lt;/w&gt;). The source's green answer marks (e,&lt;/w&gt;), a conflict between source key and the stated formula.
- [2024T3_ET_AN Q188](week-5/week-5-exam-questions.md#da5004_2024T3_ET_AN--q188) — Using the scan's blast frequency 2, la has joint count 2 and marginal counts c(l)=2,c(a)=2, hence 2/(2·2)=0.5. The curated answer key says 1.0, which is inconsistent with the stated standard formula; context prose also misstates we frequency.
- [2024T3_Q2_NA Q144](week-5/week-5-exam-questions.md#da5004_2024T3_Q2_NA--q144) — The merged pair is ee with frequency 18. Its two component positions are both e, so the one distinct token-frequency entry e is reduced by 36. The source key says 2, apparently counting pair positions rather than distinct vocabulary tokens; wording is ambiguous.
- [2025T1_Q2_NA Q135](week-5/week-5-exam-questions.md#da5004_2025T1_Q2_NA--q135) — Tracing the supplied corpus and actual BPE merge sequence leaves u,g,h,o at zero; t and &lt;/w&gt; remain. This gives four distinct types, whereas the extracted source answer is 6. The source key appears inconsistent.
- [2025T2_Q2_NA Q285](week-5/week-5-exam-questions.md#da5004_2025T2_Q2_NA--q285) — The source PDF contains the formula and stem but no option items or answer key, so the requested pair cannot be identified from the record.
- [2024T1_Q2_NA Q138](week-7/week-7-exam-questions.md#da5004_2024T1_Q2_NA--q138) — C may be read as a recommendation rather than a strict requirement; no guaranteed best performance follows.
- [2024T1_Q2_NA Q139](week-7/week-7-exam-questions.md#da5004_2024T1_Q2_NA--q139) — The source marks C and D, but the stem asks for input; do not present those as the correct input.
- [2024T1_Q2_NA Q143](week-7/week-7-exam-questions.md#da5004_2024T1_Q2_NA--q143) — An encoder-only system could be extended with iterative masked generation; the question does not specify such a procedure.
- [2024T3_ET_AN Q179](week-7/week-7-exam-questions.md#da5004_2024T3_ET_AN--q179) — Evaluation leakage must be considered if test examples were included during pretraining.
- [2024T3_ET_AN Q183](week-7/week-7-exam-questions.md#da5004_2024T3_ET_AN--q183) — An empirical ordering is not logically guaranteed by the architecture.
- [2024T3_ET_FN Q195](week-7/week-7-exam-questions.md#da5004_2024T3_ET_FN--q195) — The choices are alternative valid mappings, not two simultaneous necessary operations.
- [2024T3_ET_FN Q200](week-7/week-7-exam-questions.md#da5004_2024T3_ET_FN--q200) — The empirical outcome depends on input and checkpoint.
- [2025T1_Q2_NA Q122](week-7/week-7-exam-questions.md#da5004_2025T1_Q2_NA--q122) — The options are mutually alternative label encodings, not both necessary.
- [2025T1_Q2_NA Q123](week-7/week-7-exam-questions.md#da5004_2025T1_Q2_NA--q123) — The source marks B and C, but they are target-like rather than the input asked for.
- [2025T1_Q2_NA Q124](week-7/week-7-exam-questions.md#da5004_2025T1_Q2_NA--q124) — Gradual unfreezing has other valid schedules; this answer assumes the lecture schedule.
- [2025T1_Q2_NA Q128](week-7/week-7-exam-questions.md#da5004_2025T1_Q2_NA--q128) — Inspected source crop: malformed probability table and greedy/teacher-forcing inconsistency prevent a defensible unique loss.
- [2025T2_Q2_NA Q278](week-7/week-7-exam-questions.md#da5004_2025T2_Q2_NA--q278) — For B, an implementation may include a start token and shifted complete target; for C, span masking variants exist. Exact conventions are unspecified.
- [2025T3_Q2_NA Q118](week-7/week-7-exam-questions.md#da5004_2025T3_Q2_NA--q118) — The model mapping cannot be established rigorously from the stated C target.
- [2025T3_Q2_NA Q120](week-7/week-7-exam-questions.md#da5004_2025T3_Q2_NA--q120) — D asserts no accuracy sacrifice, which cannot be guaranteed; none of the options is fully justified.
- [2026T1_ET_AN Q3](week-7/week-7-exam-questions.md#da5004_2026T1_ET_AN--q3) — The corrupted input alone does not uniquely determine missing text; the question omits the original sentence.
- [2026T1_ET_AN Q19](week-7/week-7-exam-questions.md#da5004_2026T1_ET_AN--q19) — C is an empirical tendency, not a universal outcome; original T5 baseline uses unsupervised pretraining.
- [2026T1_ET_FN Q13](week-7/week-7-exam-questions.md#da5004_2026T1_ET_FN--q13) — A and B depend on model size, data, tasks and evaluation, and must not be interpreted as universal rankings.
- [2026T1_Q2_NA Q6](week-7/week-7-exam-questions.md#da5004_2026T1_Q2_NA--q6) — Tasks with zero base weight remain excluded.
- [2026T1_Q2_NA Q10](week-7/week-7-exam-questions.md#da5004_2026T1_Q2_NA--q10) — The comparative wording in B is task-dependent; consult the original table and uncertainty before treating as a categorical result.
- [2026T2_ET_AN Q12](week-7/week-7-exam-questions.md#da5004_2026T2_ET_AN--q12) — Masked seq-to-seq can refer to other objectives in other literature; this uses the exam’s specified family.
- [2026T2_ET_FN Q13](week-7/week-7-exam-questions.md#da5004_2026T2_ET_FN--q13) — Performance rankings depend on experimental setup.
- [2026T2_Q2_NA Q7](week-7/week-7-exam-questions.md#da5004_2026T2_Q2_NA--q7) — Practical implementations may also include EOS in the target loss.
- [2026T2_Q2_NA Q15](week-7/week-7-exam-questions.md#da5004_2026T2_Q2_NA--q15) — Other adapter variants can also train other components or use different placement.
- [2024T1_Q2_NA Q141](week-8/week-8-exam-questions.md#da5004_2024T1_Q2_NA--q141) — These loss orderings are empirical expectations, not mathematical guarantees without observed learning curves; evaluation training-set conventions also matter.
- [2024T1_Q2_NA Q142](week-8/week-8-exam-questions.md#da5004_2024T1_Q2_NA--q142) — Exact improvement requires learning curves; B does not follow as a universal claim for both models.
- [2024T1_Q2_NA Q144](week-8/week-8-exam-questions.md#da5004_2024T1_Q2_NA--q144) — The wording says N layers rather than non-embedding parameters and overstates necessity: a monotone fitted surface can improve with one axis fixed. Interpret A as a compute-efficient scaling prescription, not a theorem.
- [2024T3_ET_AN Q192](week-8/week-8-exam-questions.md#da5004_2024T3_ET_AN--q192) — Source-marked choices do not consistently match all applicable C4 rules. A alone is not a complete answer to literal 'will NOT pass as it is'. Preserve the original question and source-marked answer for exam context; do not infer a universal single-choice key.
- [2024T3_ET_FN Q192](week-8/week-8-exam-questions.md#da5004_2024T3_ET_FN--q192) — Source-marked choices do not consistently match all applicable C4 rules. A alone is not a complete answer to literal 'will NOT pass as it is'. Preserve the original question and source-marked answer for exam context; do not infer a universal single-choice key.
- [2025T1_Q2_NA Q126](week-8/week-8-exam-questions.md#da5004_2025T1_Q2_NA--q126) — Source-marked choices do not consistently match all applicable C4 rules. A alone is not a complete answer to literal 'will NOT pass as it is'. Preserve the original question and source-marked answer for exam context; do not infer a universal single-choice key.
- [2025T3_Q2_NA Q117](week-8/week-8-exam-questions.md#da5004_2025T3_Q2_NA--q117) — No costs or selectivities are specified, so 'most efficient' cannot be proven from the prompt alone. Keep the source-marked answer separate from this qualification.
- [2026T1_Q2_NA Q21](week-8/week-8-exam-questions.md#da5004_2026T1_Q2_NA--q21) — If 'pre-processing pipeline' includes final tokenisation, A is also valid. If restricted to mechanisms obtaining high-quality text, B–F is the intended set. BPE itself does not assess text quality.
- [2026T2_Q2_NA Q14](week-8/week-8-exam-questions.md#da5004_2026T2_Q2_NA--q14) — The paper's aggregate experiment does not justify a universal guarantee that filtering improves every task; no new benchmark was run here.
