---
title: "Week 7: BART, GPT-2 and T5"
week: 7
status: complete
date: 2026-12-02
prev: "[[week-5-notes|Week 5]]"
next: "[[week-8-notes|Week 8]]"
map: "[[Knowledge-Map]]"
tags: [llm/week-07, llm/pretraining]
---

# Week 7: BART, GPT-2 and T5

**Scope.** Ebook chapter 6, physical PDF pages 72–85. Week 8 begins on physical page 86. GPT-2 is decoder-only despite the ebook chapter title calling the group encoder-decoder. The source is a scope guide, and its numerical or historical assertions are not treated as authoritative. See [Week 7 Exam-Focused Notes](week-7-exam-focused-notes.md) and [Week 7 in Plain Language](../eli12/week-7-eli12.md).

## 1. Three models, three conditional distributions

| Model | Architecture and visibility | Pretraining target | Downstream use |
| --- | --- | --- | --- |
| BART | Bidirectional encoder; causal decoder with encoder cross-attention | Entire original sequence from corrupted text | Fine-tune for generation or understanding |
| GPT-2 | Decoder-only, causal self-attention | Next token given preceding tokens | Continue a task-formatted prompt; no update for zero-shot |
| T5 | Bidirectional encoder; causal decoder with encoder cross-attention | Concatenated missing spans marked by sentinels | Task-prefixed text-to-text fine-tuning |

For a token sequence $x_{1:N}$, a causal language model factorizes $p_\theta(x)=\prod_{t=1}^N p_\theta(x_t\mid x_{<t})$; training minimizes its negative log-likelihood. For corruption $\tilde{x}\sim q(\tilde{x}\mid x)$, BART minimizes

$$\mathcal L_{\mathrm{BART}}=\mathbb E_{x,\tilde{x}}\left[-\sum_{t=1}^{N}\log p_\theta(x_t\mid x_{<t},\tilde{x})\right].$$

The encoder may see all corrupted input positions; the decoder sees earlier target tokens, not future targets. Teacher forcing shifts the target right during training. At inference each generated token conditions the next. Corruption is a training distribution, not a guarantee that any particular input can be recovered uniquely.

**BART corruptions.** Token masking, token deletion, text infilling (one mask for a contiguous span), sentence permutation and document rotation are investigated. Their effectiveness depends on the task and setup; the paper finds text infilling and sentence permutation particularly effective in its experiments. BART is an encoder–decoder trained from scratch, not a literal stack of pretrained BERT and GPT weights. Its loss predicts all original target tokens, unlike T5's missing-span target.

## 2. Visibility and leakage

![Visibility masks for encoder, causal decoder and prefix LM](assets/attention-masks.png)

**Figure 1.** *Blue cells are allowed query–key pairs. The prefix language model allows the first three positions to see one another while later positions see only earlier positions and themselves; padding masks are omitted.*

For positions $i,j$ indexed from zero, ordinary causal self-attention permits $j\leq i$; the diagonal is safe because a shifted input at decoder position $i$ contains the preceding target token. For prefix length $k$, a prefix query $i<k$ permits $j<k$, while a suffix query permits $j\leq i$. In encoder–decoder attention, decoder queries `[B, h, T_y, d_k]` attend to encoder keys `[B, h, T_x, d_k]`; the score tensor is `[B, h, T_y, T_x]`. Source padding must be masked. Encoder self-attention is bidirectional over non-padding input, but cross-attention does not expose future decoder targets.

## 3. GPT-2: zero-shot task specification

GPT-2 trains causal likelihood on WebText and uses natural-language context to make a task likely to occur as a continuation. A prompt representing task $z$ and input $x$ induces $p_\theta(y\mid z,x)=\prod_t p_\theta(y_t\mid z,x,y_{<t})$. Zero-shot here means no task-specific gradient update and no labeled task examples supplied in the prompt; task description and input still provide context. GPT-2 uses byte-level BPE; its largest model has approximately 1.5 billion parameters, 48 layers, 1,600 hidden dimensions and a 1,024-token context. WebText is approximately 40 GB in the original report. GPT-2 showed transfer, not universal superiority over supervised systems. Prompt phrasing and output scoring can change results.

## 4. T5: text-to-text and span corruption

T5 represents a task as an input string and an output string. For instance, `translate English to German: That is good.` maps to `Das ist gut.`; `sst2 sentence: a delightful film` maps to a label such as `positive`. A regression value can also be rendered as a string, subject to the task's output conventions. A prefix distinguishes tasks; text-to-text formatting does not imply every input is generated from scratch or that all tasks require identical decoding constraints.

Let nonoverlapping spans $s_0,\ldots,s_{m-1}$ be replaced in the input by distinct sentinels $z_0,\ldots,z_{m-1}$. The target is $z_0s_0z_1s_1\cdots z_{m-1}s_{m-1}z_m$, with a final sentinel marking the end of the last span. The loss is causal cross-entropy on that target, conditioned on the corrupted source. Sentinels preserve correspondence between each hole and its contents. T5's baseline corrupts approximately 15% of tokens in spans with mean length 3; a single sentinel replaces each span. The decoder generates all spans as one sequence; generation itself remains autoregressive. Shorter input and target can reduce work, but actual speed depends on implementation and lengths.

### Concept → code → output → interpretation

The complete executable [01_objectives.py](codeblocks/01_objectives.py) constructs a deterministic two-span example and calculates capped task sampling probabilities. Run from `LLM/` with `uv run python 'week 7/codeblocks/01_objectives.py'`. Its recorded output is:

```text
T5 input: The <extra_id_0> sat on <extra_id_1> .
T5 target: <extra_id_0> small cat <extra_id_1> the mat <extra_id_2>
BART target: The small cat sat on the mat .
Capped probabilities: 0.0476, 0.4762, 0.4762
Temperature-2 probabilities: 0.1365, 0.4317, 0.4317
Baseline token slots: 34359738368
Fraction of 156B: 22.03%
```

The example is a construction, not a trained model result. The last sentinel does not represent a third removed span. In the comparison BART reconstructs the entire original sentence. The token arithmetic is $128\cdot512\cdot2^{19}=2^{35}$ nominal token slots; it does not establish unique examples visited or actual corpus coverage. **Ebook correction:** 34.36 billion divided by 156 billion is approximately 22%, not 0.2%; sizes and tokenization also need consistent definitions before interpreting an epoch.

## 5. T5 controlled study

The T5 study compares designs under stated parameter and compute constraints, not under a universal law. Compute, parameter count, input/output lengths and training schedule are distinct controls; one need not imply another. Encoder–decoder span denoising performs well in the reported experiments; a prefix LM is competitive in some settings. The ebook's blanket claim that denoising *always* beats causal LM and its simplified equal-FLOP equivalence are too strong without the original experimental setup and task-level results. The paper's comparisons are not proof of a universally optimal architecture.

**Objectives.** Prefix LM predicts a suffix from a visible prefix; BERT-style denoising predicts selected missing content; deshuffling asks the model to restore order; span corruption groups missing tokens. Corruption rate, span length, replacement, masking, and dropping each affect how much evidence remains and the target length. T5 selects 15% corruption and mean span length 3 as a practical baseline; comparable scores in a particular study do not imply these are optimal everywhere.

**Data.** C4 derives from filtered Common Crawl. Filtering and domain affect results as well as byte count. Reusing a small dataset for many epochs can overfit; training loss and downstream performance measure different things. “More raw data always wins” does not follow from the experiments.

**Adaptation.** A bottleneck adapter can be written $h'=h+W_{\rm up}\sigma(W_{\rm down}h+b_{\rm down})+b_{\rm up}$, where $h\in\mathbb R^D$, $W_{\rm down}\in\mathbb R^{r\times D}$ and $W_{\rm up}\in\mathbb R^{D\times r}$. Including both biases, each adapter has $2Dr+r+D$ trainable parameters. Freezing backbone weights reduces trainable parameters; activations may still be needed to propagate gradients to earlier adapters. Gradual unfreezing progressively exposes pretrained layers to updates; the schedule is a design choice and does not assure improved accuracy.

**Multi-task mixing.** Given example counts $e_i$ and cap $K$, $q_i=\min(e_i,K)/\sum_j\min(e_j,K)$. Temperature $\tau>0$ produces $p_i=q_i^{1/\tau}/\sum_j q_j^{1/\tau}$. As $\tau$ increases, nonzero task probabilities become more uniform; $\tau=1$ leaves $q$ unchanged. This is a sampling policy, not a claim that all datasets use the same units or that labels are balanced. Pretraining, joint task training, and task-specific fine-tuning are distinct stages.

**Compute allocation.** Larger models, longer training, larger batches and ensembles spend compute differently. A larger model or ensemble may increase inference cost; longer training does not necessarily do so. Equal optimizer steps are not equal compute if batch size or model size changes. The T5 results depend on benchmarks and budget; avoid extrapolating a single winner across regimes.

## 6. Checks and solutions

1. **Why can a decoder attend to its own position?** Its input is shifted right; position $t$ contains the preceding target, not the answer at $t$.
2. **A span contains four tokens. How many sentinels replace it in the T5 source?** One; its target contains the matching sentinel followed by the four tokens.
3. **For $D=768$, $r=64$, how many adapter parameters with biases?** $2(768)(64)+64+768=99{,}136$ per adapter.
4. **What changes when $\tau$ increases?** The task sampling distribution flattens over tasks with positive probability; it does not alter model output temperature.
5. **What separates prompting from fine-tuning?** Prompting changes context; fine-tuning changes parameters through gradient updates. The two can be combined.

## References and provenance

- Lewis et al. (2020), “BART: Denoising Sequence-to-Sequence Pre-training for Natural Language Generation, Translation, and Comprehension,” *ACL 2020*, 7871–7880, [doi:10.18653/v1/2020.acl-main.703](https://doi.org/10.18653/v1/2020.acl-main.703). Defines BART and its corruption objectives.
- Radford et al. (2019), “Language Models are Unsupervised Multitask Learners,” OpenAI technical report, [paper](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf). GPT-2 architecture, WebText and zero-shot evaluation; no DOI assigned in the report.
- Raffel et al. (2020), “Exploring the Limits of Transfer Learning with a Unified Text-to-Text Transformer,” *Journal of Machine Learning Research* 21(140), 1–67, [paper](https://jmlr.org/papers/v21/20-074.html). Controlled T5 study, C4 and text-to-text formulation; JMLR page does not list a DOI.
- Houlsby et al. (2019), “Parameter-Efficient Transfer Learning for NLP,” *Proceedings of ICML*, PMLR 97, 2790–2799, [paper](https://proceedings.mlr.press/v97/houlsby19a.html). Bottleneck adapters for transfer; no DOI listed by PMLR.

Reproduce the figure with `uv run python generate_week7_plots.py` from `LLM/`; the code example and exact output reside in `week 7/codeblocks/`. Ebook OCR is retained as source navigation, not as a substitute for the scanned pages.
