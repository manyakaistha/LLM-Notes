---
title: LLM Knowledge Map
tags: [llm/moc, llm/transformers]
---

# LLM — Knowledge Map

This map organizes an IIT Madras DA5004-style course for Weeks 1–8, scoped by the supplied ebook. Week 6 has no taught content. Weeks 5, 7 and 8 have source-linked revision banks; later material remains outside this extension. The ebook guides scope and primary papers adjudicate technical claims.

## Curriculum Spine

| Week | Notes | Exam-focused notes | Question bank | Core question | Status |
| :---: | :--- | :--- | :--- | :--- | :--- |
| 1 | [Week 1: From Sequence Models to Transformer Encoders](week-1/week-1-notes.md) | [Week 1: Attention and Encoder Exam Guide](week-1/week-1-exam-focused-notes.md) | [Week 1: LLM Exam Questions and Worked Answers](week-1/week-1-exam-questions.md) | How does attention address the seq2seq bottleneck and build an encoder? | Notes and worked bank available |
| 2 | [Week 2: Transformer Decoding, Position, Normalization, and Training](week-2/week-2-notes.md) | [Week 2: Transformer Decoder Exam-Focused Notes](week-2/week-2-exam-focused-notes.md) | [Week 2: LLM Exam Questions and Worked Answers](week-2/week-2-exam-questions.md) | How do decoder attention, position and training machinery complete the Transformer? | Notes and worked bank available |
| 3 | [Week 3: Language Modelling, GPT-1, and Transfer](week-3/week-3-notes.md) | [Week 3: Learn Language Modelling and Prepare for the Exam](week-3/week-3-exam-focused-notes.md) | [Week 3: LLM Exam Questions and Worked Answers](week-3/week-3-exam-questions.md) | How do autoregressive language models support GPT pre-training and task adaptation? | Notes and worked bank available |
| 4 | [Week 4: Decoding Strategies and Bidirectional Language Representation](week-4/week-4-notes.md) | [Week 4: Decoding and BERT — Exam-Focused Notes](week-4/week-4-exam-focused-notes.md) | [Week 4: LLM Exam Questions and Worked Answers](week-4/week-4-exam-questions.md) | How do decoding strategies and bidirectional BERT representations serve different language tasks? | Notes and worked bank available |
| 5 | [Week 5: Subword Tokenization and Vocabulary Learning](week-5/week-5-notes.md) | [Week 5: Tokenization Exam-Focused Notes](week-5/week-5-exam-focused-notes.md) | [Week 5 — Source-linked PYQ Bank](week-5/week-5-exam-questions.md) | How do BPE, WordPiece and unigram tokenisers learn and apply a vocabulary? | Notes and source-linked bank available |
| 6 | — | — | — | No teaching, per course clarification | Intentionally excluded |
| 7 | [Week 7: BART, GPT-2 and T5](week-7/week-7-notes.md) | [Week 7 Exam-Focused Notes](week-7/week-7-exam-focused-notes.md) | [Week 7 — Source-linked PYQ Bank](week-7/week-7-exam-questions.md) | How do GPT-2, BART and T5 formulate pre-training and transfer? | Notes and source-linked bank available |
| 8 | [Week 8 — LLM Landscape, Scaling Laws and Training Data](week-8/week-8-notes.md) | [Week 8 — Exam Revision](week-8/week-8-exam-focused-notes.md) | [Week 8 — Source-linked PYQ Bank](week-8/week-8-exam-questions.md) | How do capacity, data scale and curation interact? | Notes and source-linked bank available |

**Quiz 2:** [Essential PYQ study route](quiz-2-priority-sets.md) · [Week 5](week-5/week-5-quiz-2-essential-pyqs.md) · [Week 7](week-7/week-7-quiz-2-essential-pyqs.md) · [Week 8](week-8/week-8-quiz-2-essential-pyqs.md).

**Weeks 5–8 revision entry point:** [LLM Weeks 5–8 — PYQ Index](weeks-5-8-pyq-index.md) · [LLM Weeks 5–8 — Evidence and Answer Review Ledger](weeks-5-8-needs-review.md). Plain-language guides: [Week 5: Tokenizers Explained Simply](eli12/week-5-eli12.md) · [Week 7 in Plain Language](eli12/week-7-eli12.md) · [Week 8 — Models Need Capacity and Good Reading Material](eli12/week-8-eli12.md).

## Weekly Topics

Topic names follow `sources/topics.json`; links identify related concept notes. Some topics also require the weekly notes for full coverage.

### Week 1

- **Seq2seq and the RNN bottleneck** — [Sequence-to-Sequence Bottleneck](notes/concepts/seq2seq-bottleneck.md)
- **Bahdanau (additive) attention** — [Bahdanau Attention](notes/concepts/bahdanau-attention.md)
- **Self-attention and Q/K/V projections** — [Self-Attention](notes/concepts/self-attention.md)
- **Scaled dot-product attention and the sqrt(d_k) factor** — [Scaled Dot-Product Attention](notes/concepts/scaled-dot-product-attention.md)
- **Multi-head attention and W^O** — [Multi-Head Attention](notes/concepts/multi-head-attention.md)
- **Position-wise FFN and the encoder layer/stack** — [Position-Wise Feed-Forward Network](notes/concepts/position-wise-feed-forward.md)
- **Parameter counting for the encoder** — [Encoder Layer Parameter Count](notes/concepts/encoder-layer-parameter-count.md)

### Week 2

- **Teacher forcing** — [Teacher Forcing](notes/concepts/teacher-forcing.md)
- **Masked (causal) self-attention** — [Masked Self-Attention](notes/concepts/masked-self-attention.md)
- **Cross-attention (encoder-decoder attention)** — [Cross-Attention](notes/concepts/cross-attention.md)
- **Decoder output layer and decoder parameter counts** — [Cross-Attention](notes/concepts/cross-attention.md) · [Encoder Layer Parameter Count](notes/concepts/encoder-layer-parameter-count.md)
- **Sinusoidal positional encoding** — [Sinusoidal Positional Encoding](notes/concepts/sinusoidal-positional-encoding.md)
- **Residual connections, LayerNorm vs BatchNorm** — [Residual Connections](notes/concepts/residual-connections.md) · [Layer Normalization](notes/concepts/layer-normalization.md)
- **Training tricks: label smoothing, warm-up schedule, dropout** — [Label Smoothing](notes/concepts/label-smoothing.md) · [Learning-Rate Warmup](notes/concepts/learning-rate-warmup.md)
- **The full Transformer data flow** — [Masked Self-Attention](notes/concepts/masked-self-attention.md) · [Cross-Attention](notes/concepts/cross-attention.md) · [Position-Wise Feed-Forward Network](notes/concepts/position-wise-feed-forward.md)

### Week 3

- **Language-modelling objective, chain rule and perplexity** — [Language-Modelling Objective](notes/concepts/language-modelling-objective.md) · [Perplexity](notes/concepts/perplexity.md)
- **Ways to parameterise a language model** — [Language-Modelling Objective](notes/concepts/language-modelling-objective.md)
- **Causal language modelling with a decoder-only stack** — [Causal Language Modelling](notes/concepts/causal-language-modelling.md)
- **GPT-1 architecture and pre-train/fine-tune paradigm** — [GPT-1 Architecture](notes/concepts/gpt-1-architecture.md) · [Pretrain–Fine-tune Paradigm](notes/concepts/pretrain-finetune-paradigm.md)
- **GPT-1 parameter count (117M)** — [GPT-1 Architecture](notes/concepts/gpt-1-architecture.md)
- **Pre-training objective and teacher forcing** — [Language-Modelling Objective](notes/concepts/language-modelling-objective.md) · [Teacher Forcing](notes/concepts/teacher-forcing.md)
- **Fine-tuning GPT and the fine-tuning loss** — [Pretrain–Fine-tune Paradigm](notes/concepts/pretrain-finetune-paradigm.md) · [GPT-1 Architecture](notes/concepts/gpt-1-architecture.md)
- **Task-specific input transformations** — [Task-Specific Input Transformations](notes/concepts/task-specific-input-transformations.md)

### Week 4

- **Exhaustive and greedy search** — [Greedy and Beam Search](notes/concepts/greedy-and-beam-search.md)
- **Beam search and length normalisation** — [Greedy and Beam Search](notes/concepts/greedy-and-beam-search.md)
- **Top-k sampling and temperature** — [Top-k and Top-p Sampling](notes/concepts/top-k-top-p-sampling.md) · [Temperature Scaling](notes/concepts/temperature-scaling.md)
- **Top-p (nucleus) sampling and repetition issues** — [Top-k and Top-p Sampling](notes/concepts/top-k-top-p-sampling.md)
- **BERT masked language modelling (80/10/10)** — [BERT Masked Language Modelling](notes/concepts/bert-masked-language-modelling.md)
- **NSP, [CLS]/[SEP] and the three input embeddings** — [Next Sentence Prediction](notes/concepts/next-sentence-prediction.md) · [BERT Input Embeddings](notes/concepts/bert-input-embeddings.md)
- **BERT sizes and parameter counts** — [BERT Parameter Count](notes/concepts/bert-parameter-count.md)
- **BERT fine-tuning heads and GPT vs BERT** — [Pretrain–Fine-tune Paradigm](notes/concepts/pretrain-finetune-paradigm.md) · [BERT Masked Language Modelling](notes/concepts/bert-masked-language-modelling.md) · [GPT-1 Architecture](notes/concepts/gpt-1-architecture.md)

## Concept Taxonomy

### Weeks 5–8

- Tokenisation: [Byte-Pair Encoding](notes/concepts/w5-byte-pair-encoding.md) · [WordPiece Scoring](notes/concepts/w5-wordpiece-scoring.md) · [Unigram Language-Model Tokenization](notes/concepts/w5-unigram-tokenization.md).
- Model families and transfer: [GPT-2, BART and T5](week-7/week-7-notes.md) · [Pretrain–Fine-tune Paradigm](notes/concepts/pretrain-finetune-paradigm.md).
- Scaling and data: [Scaling Laws for Language Models](notes/concepts/w8-scaling-laws.md) · [Training Data Curation](notes/concepts/w8-data-curation.md).

### Attention family
[Sequence-to-Sequence Bottleneck](notes/concepts/seq2seq-bottleneck.md) · [Bahdanau Attention](notes/concepts/bahdanau-attention.md) · [Self-Attention](notes/concepts/self-attention.md) · [Scaled Dot-Product Attention](notes/concepts/scaled-dot-product-attention.md) · [Multi-Head Attention](notes/concepts/multi-head-attention.md) · [Masked Self-Attention](notes/concepts/masked-self-attention.md) · [Cross-Attention](notes/concepts/cross-attention.md)

### Transformer components & training
[Position-Wise Feed-Forward Network](notes/concepts/position-wise-feed-forward.md) · [Encoder Layer Parameter Count](notes/concepts/encoder-layer-parameter-count.md) · [Sinusoidal Positional Encoding](notes/concepts/sinusoidal-positional-encoding.md) · [Residual Connections](notes/concepts/residual-connections.md) · [Layer Normalization](notes/concepts/layer-normalization.md) · [Label Smoothing](notes/concepts/label-smoothing.md) · [Learning-Rate Warmup](notes/concepts/learning-rate-warmup.md) · [Teacher Forcing](notes/concepts/teacher-forcing.md)

### Language modelling & GPT
[Language-Modelling Objective](notes/concepts/language-modelling-objective.md) · [Perplexity](notes/concepts/perplexity.md) · [Causal Language Modelling](notes/concepts/causal-language-modelling.md) · [GPT-1 Architecture](notes/concepts/gpt-1-architecture.md) · [Pretrain–Fine-tune Paradigm](notes/concepts/pretrain-finetune-paradigm.md) · [Task-Specific Input Transformations](notes/concepts/task-specific-input-transformations.md)

### Decoding
[Greedy and Beam Search](notes/concepts/greedy-and-beam-search.md) · [Top-k and Top-p Sampling](notes/concepts/top-k-top-p-sampling.md) · [Temperature Scaling](notes/concepts/temperature-scaling.md)

### BERT
[BERT Masked Language Modelling](notes/concepts/bert-masked-language-modelling.md) · [BERT Input Embeddings](notes/concepts/bert-input-embeddings.md) · [Next Sentence Prediction](notes/concepts/next-sentence-prediction.md) · [BERT Parameter Count](notes/concepts/bert-parameter-count.md)

## Central Governing Paradigm

```text
seq2seq → attention → self-attention → full Transformer
                                          ├→ decoder-only (GPT) → decoding
                                          └→ encoder-only (BERT) → task predictions
```

## Exam Resources and Sources

- [LLM Exam Question Index — Weeks 1–4](exam-question-index.md) and [LLM Exam Study Guide — Weeks 1–4](exam-study-guide.md) cover the earlier material; [LLM Weeks 5–8 — PYQ Index](weeks-5-8-pyq-index.md) provides the complete target-week classification and banks.
- [How this was checked](how-this-was-checked.md) summarises the verification of routing, banks and links. The course ebook is a third-party document and is not republished; the notes cite its page numbers. The extracted exam papers and their scans are in the paper archive.

**Answer provenance:** All answers are derived; none are official answer keys.
