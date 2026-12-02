---
title: "Scaling Laws for Language Models"
map: "[[Knowledge-Map]]"
tags: [llm/scaling, llm/week-08]
---

# Scaling Laws for Language Models

**Formal definition.** A language-model scaling law is an empirical relationship between a loss measure and quantities such as parameter count, training tokens and training compute. The relationship is fitted in a specified architecture, data distribution and optimisation regime. Kaplan's joint fit uses non-embedding parameter count $N$ and dataset-token count $D$; it is not interchangeable with every additive power-law formula used in later work or exam questions. Its constants normalise a fit rather than prescribe a recommended model size. **Why it matters here:** fixed-compute reasoning couples capacity and token exposure. Under the dense approximation $C\approx6ND$, doubling parameters halves affordable processed tokens. Chinchilla-style compute-optimal allocation balances those quantities; inference-aware choices may favour a smaller model trained longer. Unique corpus tokens and processed tokens differ when data repeats. A predicted reduction in held-out cross-entropy is not evidence of improved factuality, alignment or arbitrary downstream performance.

**Appears in:** [Week 8 — LLM Landscape, Scaling Laws and Training Data](../../week-8/week-8-notes.md) · [Week 8 — Exam Revision](../../week-8/week-8-exam-focused-notes.md) · [Week 8 — Source-linked PYQ Bank](../../week-8/week-8-exam-questions.md).

## Related

[Training Data Curation](w8-data-curation.md) · [Language-Modelling Objective](language-modelling-objective.md) · [Perplexity](perplexity.md).
