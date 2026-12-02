---
title: "LLM Exam Study Guide — Weeks 1–4"
status: complete
date: 2026-11-13
map: "[[Knowledge-Map]]"
tags: [llm/exam-study, llm/moc]
---

# LLM Exam Study Guide — Weeks 1–4

**For weeks 5–8:** start at [LLM Weeks 5–8 — PYQ Index](weeks-5-8-pyq-index.md). Week 6 has no taught content. Quiz 2 is cumulative through week 8 with the stated emphasis on weeks 5–6; the final/end term is cumulative through week 12 with emphasis on weeks 8–12. Study by tested topic rather than assuming that an exam label determines its week.

**Navigation:** [Knowledge Map](Knowledge-Map.md) · [Question index](exam-question-index.md)

## Frequency and marks ranking

For each topic, **score = occurrences × mean marks per occurrence = total routed marks** across its directly assigned questions. Occurrences are repeated paper records, so an item repeated across papers contributes repeatedly. This is a descriptive review-priority measure for the supplied corpus, not a prediction of future exam marks; questions may carry multiple topic IDs.

| Rank | Week | Topic ID and name | Occurrences | Total marks | Score | Bank checklist | Study notes |
| ---: | ---: | :--- | ---: | ---: | ---: | :--- | :--- |
| 1 | 1 | `w1-self-attention-qkv` — Self-attention and Q/K/V projections | 30 | 81 | 81 | [Checklist](week-1/week-1-exam-questions.md#topic-self-attention-and-qkv-projections) | [Week 1 notes](week-1/week-1-notes.md) |
| 2 | 4 | `w4-topk-temperature` — Top-k sampling and temperature | 22 | 61 | 61 | [Checklist](week-4/week-4-exam-questions.md#topic-top-k-sampling-and-temperature) | [Week 4 notes](week-4/week-4-notes.md) |
| 3 | 1 | `w1-multi-head-attention` — Multi-head attention and W^O | 17 | 45 | 45 | [Checklist](week-1/week-1-exam-questions.md#topic-multi-head-attention-and-wo) | [Week 1 notes](week-1/week-1-notes.md) |
| 4 | 2 | `w2-residual-layernorm` — Residual connections, LayerNorm vs BatchNorm | 21 | 42 | 42 | [Checklist](week-2/week-2-exam-questions.md#topic-residual-connections-layernorm-vs-batchnorm) | [Week 2 notes](week-2/week-2-notes.md) |
| 5 | 4 | `w4-exhaustive-greedy` — Exhaustive and greedy search | 15 | 42 | 42 | [Checklist](week-4/week-4-exam-questions.md#topic-exhaustive-and-greedy-search) | [Week 4 notes](week-4/week-4-notes.md) |
| 6 | 4 | `w4-topp-nucleus` — Top-p (nucleus) sampling and repetition issues | 15 | 40 | 40 | [Checklist](week-4/week-4-exam-questions.md#topic-top-p-nucleus-sampling-and-repetition-issues) | [Week 4 notes](week-4/week-4-notes.md) |
| 7 | 2 | `w2-masked-self-attention` — Masked (causal) self-attention | 15 | 39 | 39 | [Checklist](week-2/week-2-exam-questions.md#topic-masked-causal-self-attention) | [Week 2 notes](week-2/week-2-notes.md) |
| 8 | 1 | `w1-encoder-parameter-count` — Parameter counting for the encoder | 14 | 37 | 37 | [Checklist](week-1/week-1-exam-questions.md#topic-parameter-counting-for-the-encoder) | [Week 1 notes](week-1/week-1-notes.md) |
| 9 | 1 | `w1-scaled-dot-product` — Scaled dot-product attention and the sqrt(d_k) factor | 14 | 36 | 36 | [Checklist](week-1/week-1-exam-questions.md#topic-scaled-dot-product-attention-and-the-sqrtd_k-factor) | [Week 1 notes](week-1/week-1-notes.md) |
| 10 | 4 | `w4-beam-search` — Beam search and length normalisation | 13 | 36 | 36 | [Checklist](week-4/week-4-exam-questions.md#topic-beam-search-and-length-normalisation) | [Week 4 notes](week-4/week-4-notes.md) |
| 11 | 2 | `w2-positional-encoding` — Sinusoidal positional encoding | 11 | 28 | 28 | [Checklist](week-2/week-2-exam-questions.md#topic-sinusoidal-positional-encoding) | [Week 2 notes](week-2/week-2-notes.md) |
| 12 | 4 | `w4-bert-finetuning` — BERT fine-tuning heads and GPT vs BERT | 11 | 26 | 26 | [Checklist](week-4/week-4-exam-questions.md#topic-bert-fine-tuning-heads-and-gpt-vs-bert) | [Week 4 notes](week-4/week-4-notes.md) |
| 13 | 3 | `w3-language-modelling` — Language-modelling objective, chain rule and perplexity | 10 | 22 | 22 | [Checklist](week-3/week-3-exam-questions.md#topic-language-modelling-objective-chain-rule-and-perplexity) | [Week 3 notes](week-3/week-3-notes.md) |
| 14 | 1 | `w1-ffn-encoder-stack` — Position-wise FFN and the encoder layer/stack | 8 | 22 | 22 | [Checklist](week-1/week-1-exam-questions.md#topic-position-wise-ffn-and-the-encoder-layerstack) | [Week 1 notes](week-1/week-1-notes.md) |
| 15 | 3 | `w3-causal-lm` — Causal language modelling with a decoder-only stack | 8 | 22 | 22 | [Checklist](week-3/week-3-exam-questions.md#topic-causal-language-modelling-with-a-decoder-only-stack) | [Week 3 notes](week-3/week-3-notes.md) |
| 16 | 2 | `w2-teacher-forcing` — Teacher forcing | 8 | 18 | 18 | [Checklist](week-2/week-2-exam-questions.md#topic-teacher-forcing) | [Week 2 notes](week-2/week-2-notes.md) |
| 17 | 3 | `w3-gpt1-parameter-count` — GPT-1 parameter count (117M) | 7 | 16 | 16 | [Checklist](week-3/week-3-exam-questions.md#topic-gpt-1-parameter-count-117m) | [Week 3 notes](week-3/week-3-notes.md) |
| 18 | 4 | `w4-bert-nsp-inputs` — NSP, [CLS]/[SEP] and the three input embeddings | 6 | 14 | 14 | [Checklist](week-4/week-4-exam-questions.md#topic-nsp-clssep-and-the-three-input-embeddings) | [Week 4 notes](week-4/week-4-notes.md) |
| 19 | 3 | `w3-pretraining-objective` — Pre-training objective and teacher forcing | 5 | 14 | 14 | [Checklist](week-3/week-3-exam-questions.md#topic-pre-training-objective-and-teacher-forcing) | [Week 3 notes](week-3/week-3-notes.md) |
| 20 | 2 | `w2-cross-attention` — Cross-attention (encoder-decoder attention) | 5 | 12 | 12 | [Checklist](week-2/week-2-exam-questions.md#topic-cross-attention-encoder-decoder-attention) | [Week 2 notes](week-2/week-2-notes.md) |
| 21 | 3 | `w3-finetuning` — Fine-tuning GPT and the fine-tuning loss | 4 | 12 | 12 | [Checklist](week-3/week-3-exam-questions.md#topic-fine-tuning-gpt-and-the-fine-tuning-loss) | [Week 3 notes](week-3/week-3-notes.md) |
| 22 | 1 | `w1-bahdanau-attention` — Bahdanau (additive) attention | 4 | 10 | 10 | [Checklist](week-1/week-1-exam-questions.md#topic-bahdanau-additive-attention) | [Week 1 notes](week-1/week-1-notes.md) |
| 23 | 2 | `w2-full-transformer` — The full Transformer data flow | 4 | 10 | 10 | [Checklist](week-2/week-2-exam-questions.md#topic-the-full-transformer-data-flow) | [Week 2 notes](week-2/week-2-notes.md) |
| 24 | 3 | `w3-gpt1-architecture` — GPT-1 architecture and pre-train/fine-tune paradigm | 4 | 9 | 9 | [Checklist](week-3/week-3-exam-questions.md#topic-gpt-1-architecture-and-pre-trainfine-tune-paradigm) | [Week 3 notes](week-3/week-3-notes.md) |
| 25 | 2 | `w2-decoder-output-and-params` — Decoder output layer and decoder parameter counts | 4 | 8 | 8 | [Checklist](week-2/week-2-exam-questions.md#topic-decoder-output-layer-and-decoder-parameter-counts) | [Week 2 notes](week-2/week-2-notes.md) |
| 26 | 4 | `w4-bert-mlm` — BERT masked language modelling (80/10/10) | 3 | 6 | 6 | [Checklist](week-4/week-4-exam-questions.md#topic-bert-masked-language-modelling-801010) | [Week 4 notes](week-4/week-4-notes.md) |
| 27 | 1 | `w1-seq2seq-bottleneck` — Seq2seq and the RNN bottleneck | 2 | 5 | 5 | [Checklist](week-1/week-1-exam-questions.md#topic-seq2seq-and-the-rnn-bottleneck) | [Week 1 notes](week-1/week-1-notes.md) |
| 28 | 4 | `w4-bert-architecture-params` — BERT sizes and parameter counts | 2 | 5 | 5 | [Checklist](week-4/week-4-exam-questions.md#topic-bert-sizes-and-parameter-counts) | [Week 4 notes](week-4/week-4-notes.md) |
| 29 | 2 | `w2-training-tricks` — Training tricks: label smoothing, warm-up schedule, dropout | 1 | 3 | 3 | [Checklist](week-2/week-2-exam-questions.md#topic-training-tricks-label-smoothing-warm-up-schedule-dropout) | [Week 2 notes](week-2/week-2-notes.md) |
| 30 | 3 | `w3-task-input-formats` — Task-specific input transformations | 1 | 3 | 3 | [Checklist](week-3/week-3-exam-questions.md#topic-task-specific-input-transformations) | [Week 3 notes](week-3/week-3-notes.md) |
| 31 | 3 | `w3-model-parameterisations` — Ways to parameterise a language model | 0 | 0 | 0 | [Checklist](week-3/week-3-exam-questions.md#topic-ways-to-parameterise-a-language-model) | [Week 3 notes](week-3/week-3-notes.md) |

## Reading order by week

**Week 1.** Read the linked notes in their syllabus order: Seq2seq and the RNN bottleneck → Bahdanau (additive) attention → Self-attention and Q/K/V projections → Scaled dot-product attention and the sqrt(d_k) factor → Multi-head attention and W^O → Position-wise FFN and the encoder layer/stack → Parameter counting for the encoder. Then use the linked question bank checklist to identify direct evidence and work the routed occurrences in paper order. Topics without direct evidence remain part of the curriculum and should still be revised.

**Week 2.** Read the linked notes in their syllabus order: Teacher forcing → Masked (causal) self-attention → Cross-attention (encoder-decoder attention) → Decoder output layer and decoder parameter counts → Sinusoidal positional encoding → Residual connections, LayerNorm vs BatchNorm → Training tricks: label smoothing, warm-up schedule, dropout → The full Transformer data flow. Then use the linked question bank checklist to identify direct evidence and work the routed occurrences in paper order. Topics without direct evidence remain part of the curriculum and should still be revised.

**Week 3.** Read the linked notes in their syllabus order: Language-modelling objective, chain rule and perplexity → Ways to parameterise a language model → Causal language modelling with a decoder-only stack → GPT-1 architecture and pre-train/fine-tune paradigm → GPT-1 parameter count (117M) → Pre-training objective and teacher forcing → Fine-tuning GPT and the fine-tuning loss → Task-specific input transformations. Then use the linked question bank checklist to identify direct evidence and work the routed occurrences in paper order. Topics without direct evidence remain part of the curriculum and should still be revised.

**Week 4.** Read the linked notes in their syllabus order: Exhaustive and greedy search → Beam search and length normalisation → Top-k sampling and temperature → Top-p (nucleus) sampling and repetition issues → BERT masked language modelling (80/10/10) → NSP, [CLS]/[SEP] and the three input embeddings → BERT sizes and parameter counts → BERT fine-tuning heads and GPT vs BERT. Then use the linked question bank checklist to identify direct evidence and work the routed occurrences in paper order. Topics without direct evidence remain part of the curriculum and should still be revised.
