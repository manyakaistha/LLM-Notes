---
title: "Week 8 — LLM Landscape, Scaling Laws and Training Data"
week: 8
status: complete
date: 2026-12-02
prev: "[[week-7-notes]]"
map: "[[Knowledge-Map]]"
tags: [llm/week-08, llm/scaling, llm/data]
concepts: ["[[w8-scaling-laws]]", "[[w8-data-curation]]"]
---

# Week 8 — LLM Landscape, Scaling Laws and Training Data

**Navigation:** [Week 7](../week-7/week-7-notes.md) · [LLM Knowledge Map](../Knowledge-Map.md) · [Revision](week-8-exam-focused-notes.md) · [PYQs](week-8-exam-questions.md) · [Plain-language guide](../eli12/week-8-eli12.md)

## Abstract

Language-model quality depends jointly on model capacity, training exposure and the distribution of the training corpus. This week develops the post-T5 model landscape, the empirical Kaplan loss surface, and a reproducible data-curation pipeline. Fixed-compute reasoning separates parameter count from the number of tokens processed, while source weighting explains why training exposure differs from unique corpus size. Exact and approximate deduplication address different equivalence relations and can alter both memorisation and evaluation validity. The executed laboratory evaluates an analytical loss fit and processes a four-document teaching corpus; it does not train or benchmark an LLM.

## 1. Source scope and learning sequence

**Ebook boundary:** physical PDF pages **86–98**, printed pages 85–97, chapter numbered **7** but explicitly titled **Week 8**. The supplied December attachment is preserved as `sources/ebook/LLM_Master_Ebook_user_2026-12-02.pdf`. Chapter numbering must not be mistaken for week numbering. Week 6 has no teaching and receives no classification.

| Unit | Ebook sections | Required result |
| :--- | :--- | :--- |
| Model landscape | 7.1–7.2 | Distinguish architectures, active parameters and design choices |
| Scaling | 7.3 | Substitute into the joint loss surface and identify bottlenecks |
| Corpus design | 7.4–7.5 | Separate scale, quality, diversity and archive formats |
| Cleaning | 7.6–7.8 | Trace CCNet, C4, RefinedWeb and SETU-style pipelines |
| Deduplication | 7.9 | Explain memorisation, contamination and approximate matching |
| Mixtures and revision | 7.10–7.17 | Calculate source exposure and articulate filtering trade-offs |

**Scope limit:** names such as RoPE, GQA and FlashAttention appear in the architecture survey. Their detailed derivations and long-context algorithms belong to later weeks. Alignment appears as a landscape stage; PPO, DPO and detailed RLHF are outside this week's taught derivations.

## 2. The model landscape: three separate decisions

**Architecture** determines information flow. Encoder-only models produce bidirectional representations; decoder-only models factor a sequence autoregressively; encoder-decoder models condition an autoregressive output on a separately encoded input. A denoising objective does not uniquely determine architecture: BERT, BART and T5 differ in what is predicted and how input and output are represented.

**Pre-training objective** defines the statistical task. For causal language modelling,

$$\mathcal L_{CLM}=-\frac{1}{D}\sum_{t=1}^{D}\log p_\theta(x_t\mid x_{<t}).$$

**Post-training** changes behaviour after pre-training. Instruction tuning and preference alignment help a model follow instructions; lower pre-training loss alone does not establish factuality, safety or reasoning competence.

| Family | Structural distinction | Exam-relevant association |
| :--- | :--- | :--- |
| GPT-3 | Dense causal decoder | Few-shot task descriptions in the prompt |
| Gopher | Dense causal decoder | MassiveText curation |
| GLaM | Sparse mixture of experts | Total parameters differ from parameters activated per token |
| OPT | Dense causal decoder | Open research replication and training documentation |
| LLaMA | Dense causal decoder | Strong data curation and substantial token exposure |
| InstructGPT | Post-trained GPT-family model | Supervised demonstrations and preference alignment |

**The dangerous misconception:** a mixture-of-experts model uses every parameter on every token. **Why this is false:** a router selects a subset of expert FFNs, while shared attention and other components remain active. Total checkpoint size, active compute and memory traffic are different quantities. A design survey cannot support a universal speedup claim.

### 2.1 The design-choice matrix

| Component | Examples | What the choice changes |
| :--- | :--- | :--- |
| Position information | Learned absolute, relative bias, RoPE, ALiBi | How sequence order enters attention |
| Attention | Full, sparse, MHA, MQA, GQA | Connectivity or sharing of key/value heads |
| Implementation | FlashAttention | Evaluation strategy and memory traffic for attention |
| Normalisation | LayerNorm, RMSNorm; pre/post placement | Feature transformation and gradient path |
| FFN | ReLU, GELU, gated FFNs; dense or MoE | Nonlinearity and conditional capacity |
| Optimiser | AdamW, Adafactor | Parameter updates and optimiser-state requirements |

These are separate axes. FlashAttention is not itself a sparse attention pattern. Pre-normalisation does not guarantee that warm-up is unnecessary. RoPE does not guarantee accurate extrapolation beyond the trained context. GQA configuration varies between model sizes and releases; avoid assigning one recipe to every model bearing the same family name.

## 3. Scaling laws: equations, limits and compute

### 3.1 Joint Kaplan surface

Let $N$ count **non-embedding parameters** and $D$ count training-dataset tokens in the fitted Kaplan setting. With natural-log cross-entropy in nats/token,

$$L(N,D)=\left[\left(\frac{N_c}{N}\right)^{\alpha_N/\alpha_D}+\frac{D_c}{D}\right]^{\alpha_D},$$

$$N_c=8.8\times10^{13},\quad D_c=5.4\times10^{13},\quad \alpha_N=0.076,\quad\alpha_D=0.095.$$

The ratios are dimensionless. $N_c$ and $D_c$ are fitted normalisation constants; they are not recommended model and dataset sizes. The fit is empirical and regime-dependent. Extrapolating it to zero loss is not a theorem about the entropy of natural language.

Define $A=(N_c/N)^{\alpha_N/\alpha_D}$ and $B=D_c/D$. Then $L=(A+B)^{\alpha_D}$ and

$$\frac{\partial\log L}{\partial\log N}=-\alpha_N\frac{A}{A+B},\qquad
\frac{\partial\log L}{\partial\log D}=-\alpha_D\frac{B}{A+B}.$$

**Interpretation:** when $B\gg A$, adding data has the larger marginal benefit and adding parameters has diminishing returns. When $A\gg B$, the reverse holds. In the limits,

$$D\to\infty:\ L\to(N_c/N)^{\alpha_N},\qquad N\to\infty:\ L\to(D_c/D)^{\alpha_D}.$$

The second limit depends on $D^{-0.095}$, not $D^{-0.076}$.

![Analytical Kaplan loss slices](assets/01_scaling_surface.png)

**Figure 1.** *Analytical slices of the Kaplan fitted surface at three fixed dataset sizes. The plateau at large parameter counts reflects the finite-data term. Curves are formula evaluations, not measured training runs.*

### 3.2 Fixed-compute reasoning

For a dense Transformer, a common coarse training estimate is

$$C\approx6ND\quad\text{FLOPs}.$$

Here $D$ must count tokens **processed**, including repeated epochs, when estimating executed training work. This estimate omits architecture-dependent attention terms, embedding details, optimiser overhead and hardware utilisation. It is not a latency prediction and requires adaptation for MoE.

Under $ND=C/6$, doubling $N$ halves affordable $D$. Increasing both at fixed compute is impossible under this approximation. Chinchilla's fitted compute-optimal prescription has model parameters and tokens growing approximately together; the often-quoted $D\approx20N$ is a practical fitted relation, not a universal constant for every tokenizer, corpus or inference budget.

For an additive model $L=L_\infty+aN^{-\alpha}+bD^{-\beta}$, substitute $D=C/(6N)$ and differentiate:

$$\alpha aN^{-\alpha}=\beta bD^{-\beta},\qquad
N_{opt}\propto C^{\beta/(\alpha+\beta)},\quad
D_{opt}\propto C^{\alpha/(\alpha+\beta)}.$$

Equal fitted exponents yield square-root scaling in each quantity. This derivation is for the stated additive model; it must not be substituted silently into the different Kaplan surface. Inference-aware training may deliberately use more tokens for a smaller model to reduce repeated deployment cost.

## 4. Training data: scale, quality and diversity

**Scale** counts usable tokens. **Quality** describes relevance, coherence and informativeness under a chosen policy. **Diversity** describes coverage across domains, languages and styles. A large corpus can be repetitive; a carefully filtered corpus can exclude dialects or technical material.

| Corpus | Stable association | Caution |
| :--- | :--- | :--- |
| C4 | English Common Crawl cleaning; T5 | Heuristics remove some valid content |
| mC4 | Multilingual Common Crawl variant | Not simply an English-only C4 enlargement |
| The Pile | 22 component datasets | Component licences and duplicate rates differ |
| RefinedWeb | Strongly filtered web data for Falcon | Released subset differs from full corpus |
| ROOTS | Multilingual corpus used for BLOOM | Language mix and documentation matter |
| The Stack | Source-code corpus | Code licensing and decontamination matter |
| RedPajama | Open corpus efforts with versioned recipes | v1 and v2 are different releases |
| Dolma | Documented multi-source corpus for OLMo | Specify version when quoting size |
| Sangraha | Indian-language collection with web/OCR/ASR sources | Distinguish full collection from verified subsets |

**Unit rule:** bytes, documents, unique tokens and processed tokens are not interchangeable. Token counts depend on tokenisation. No dataset-size table here treats the ebook's inconsistent release-specific counts as fixed scientific constants.

### 4.1 Common Crawl formats

| Format | Contents | Typical use |
| :--- | :--- | :--- |
| WARC | Archived HTTP responses, headers and payloads including HTML | Custom extraction and provenance |
| WAT | Derived metadata, including links | Metadata and link analysis |
| WET | Extracted plain text | Cheaper starting point for text processing |

WAT is not the cleaned training text. WET still needs cleaning, deduplication and policy checks. WARC allows stronger extraction control at greater processing cost.

## 5. Cleaning pipelines and their failure modes

**Canonical flow:** extraction → language identification → quality filtering → content/PII policy → deduplication → decontamination → tokenisation and packing. Implementations may change the order or interleave passes; each stage should retain provenance and record its selection rule.

![Synthetic cleaning-stage attrition](assets/02_data_pipeline.png)

**Figure 2.** *A synthetic 100-document example illustrates successive retention. The displayed counts are explicitly invented teaching inputs, not measurements of Common Crawl or any named pipeline.*

**CCNet:** extract paragraphs, identify language, deduplicate and score text using a language model trained on a reference corpus such as Wikipedia. Lower perplexity indicates stronger fit to that reference distribution. Head/middle/tail are **quality buckets ordered by perplexity**, not physical top/middle/bottom portions of a webpage. The reference distribution can disadvantage valid specialist or minority-language text.

**C4:** applies English-language and heuristic text filters, including terminal punctuation rules, removal associated with boilerplate such as “lorem ipsum”, code-like curly brackets and a bad-word list, together with deduplication. Specify whether the rule operates on a line or a whole document: dropping a whole page for one flagged substring can discard useful paragraphs. Removing code may suit one corpus and undermine a coding model.

**RefinedWeb:** extracts text from web archives, applies language/quality heuristics and combines approximate document-level with exact substring deduplication. Results support the usefulness of well-filtered web data under studied conditions; they do not prove every web-only corpus beats every curated mixture.

**SETU/Sangraha-style multilingual collection:** web extraction, OCR of scanned material and ASR of audio broaden language coverage. OCR and ASR introduce recognition errors that need separate quality checks. A language identifier may confuse related languages and romanised text.

**PII removal:** pattern matching can catch an email address; it cannot establish that all personal information is gone. Names, contextual identifiers and obfuscated addresses require broader methods. False positives can remove useful content. Content filtering and privacy filtering are different objectives.

## 6. Exact, fuzzy and substring deduplication

For normalisation function $g$, exact document deduplication tests $g(d_i)=g(d_j)$. Hashing provides a compact lookup; collisions and aggressive normalisation require a stated policy. An identical paragraph in two otherwise different documents will escape whole-document exact deduplication.

For sets of token shingles $S_i,S_j$, define

$$J(S_i,S_j)=\frac{|S_i\cap S_j|}{|S_i\cup S_j|}.$$

A MinHash component uses a shared random hash ordering and keeps its minimum. Under ideal min-wise hashing,

$$P[h_{min}(S_i)=h_{min}(S_j)]=J(S_i,S_j).$$

With $m$ independent components, the matching fraction estimates Jaccard similarity. LSH with $b$ bands of $r$ components produces candidate-pair probability

$$P(\text{candidate}\mid J)=1-(1-J^r)^b.$$

This is probabilistic candidate generation, not guaranteed semantic equivalence. Shingling can miss paraphrases with little lexical overlap; shared templates can create false matches. Exact substring methods catch copied spans even when entire documents differ. Bloom filters support approximate membership with false positives; they do not directly measure semantic similarity.

**Why duplicates matter:** repeated passages receive repeated gradient updates, encourage memorisation and change effective sample weighting. Train/evaluation overlap can inflate evaluation results. Deduplication inside training data does not by itself prove that the evaluation set is uncontaminated. Split-aware decontamination must examine overlap with held-out data.

## 7. Mixing distributions and effective epochs

For source distributions $p_s(x)$ and mixture weights $w_s\ge0$, $\sum_s w_s=1$,

$$p_{train}(x)=\sum_s w_s p_s(x).$$

For a processed-token budget $D_{run}$ and source size $D_s$, expected token exposure is $w_sD_{run}$ and effective epochs are

$$e_s=\frac{w_sD_{run}}{D_s}.$$

A small source with high weight repeats frequently. Oversampling can support a low-resource language but also amplify errors or memorisation. Temperature smoothing often starts from source proportions $q_s$ and uses $w_s=q_s^{1/T}/\sum_jq_j^{1/T}$. At $T=1$ this preserves proportions; as $T\to\infty$ it approaches uniform weights across nonempty sources. These weights refer to the chosen sampling unit; document-level weights need not equal token-level weights.

## 8. Concept → Code → Output → Interpretation

**Concept:** evaluate the loss fit, calculate source exposure and compare exact versus shingle-based duplicate detection. The complete executable is [01_scaling_and_data.py](codeblocks/01_scaling_and_data.py); its unchanged captured output is [01_scaling_and_data.txt](codeblocks/01_scaling_and_data.txt).

**Code and execution:** from `LLM/`, run `uv run python 'week 8/codeblocks/01_scaling_and_data.py'`. All inputs are fixed teaching inputs: two analytical loss evaluations, one dense FLOP estimate and four short documents. No dataset training, benchmark repetitions or hardware timing occurs.

**Output:**

```text
Kaplan prediction N=100000000 D=10000000 loss=4.365262 nats/token
Kaplan prediction N=100000000 D=100000000 loss=3.537651 nats/token
Dense compute estimate 6ND=5.880e+21 FLOPs
web: sampled_tokens=500 effective_epochs=0.50
books: sampled_tokens=300 effective_epochs=3.00
code: sampled_tokens=200 effective_epochs=1.00
Exact dedup: input=4 retained=3 normalized_hashes=3
Three-word shingle Jaccard(doc1,doc3)=0.666667
PII teaching example: Contact [EMAIL] for details.
```

**Interpretation:** increasing $D$ reduces predicted loss at fixed $N$; the formula says nothing about the wall-clock time required. The small book source sees three effective epochs despite only a 30% mixture weight. Exact matching removes the identical second document but keeps the altered third document. Their three-word shingles have four shared elements and six union elements, yielding $2/3$. The email substitution illustrates one pattern rule and makes no claim of comprehensive anonymisation.

## 9. Mastery checks with solutions

1. **At fixed $C=6ND$, what happens if parameter count triples?** Affordable processed tokens become $D/3$. Better performance is not guaranteed because capacity and data change in opposite directions.
2. **Why can 100B unique tokens produce 500B processed tokens?** Five full epochs process each token five times. Compute depends on the latter; diversity does not increase fivefold.
3. **A 20B-token source receives 10% of a 1T-token run. What is its exposure?** $0.1\times10^{12}=10^{11}$ tokens, or five effective epochs.
4. **Does lower reference-LM perplexity mean universally better data?** No. It measures fit to a reference distribution and can reject valuable out-of-domain material.
5. **Can exact hashing catch a copied paragraph embedded in a changed document?** Whole-document hashing cannot; paragraph/span methods or appropriate approximate matching are needed.
6. **Does low validation loss prove no contamination?** No. Overlap may itself lower that loss. Audit held-out overlap and retain provenance.
7. **Why not compare token counts across arbitrary tokenizers?** The segmentation and resulting sequence lengths differ. Record tokenizer/version alongside token totals and loss units.

## 10. Scientific applications and constraints

**Multilingual pre-training:** target broad language competence; use $w_s$ to allocate exposure and measure language-specific held-out behaviour. Failure modes include language-ID bias and oversampling corrupted OCR.

**Code models:** preserve source-code structure and choose code-domain filters. An English-prose punctuation filter can destroy useful code; duplicate repositories can contaminate code evaluations.

**Domain models:** mix general and specialist data while tracking $e_s$. Excessive specialist repetition can trade broad competence for memorised narrow text.

**Efficient deployment:** select training-time $N,D$ using both training cost and future inference demand. A training-only optimum can be expensive to serve repeatedly.

## 11. Handoff and references

The week establishes capacity–data trade-offs and the distribution entering optimisation. Later long-context weeks examine the attention and positional mechanisms only surveyed here. Use [Week 8 — Source-linked PYQ Bank](week-8-exam-questions.md) for actual historical questions and [LLM Weeks 5–8 — PYQ Index](../weeks-5-8-pyq-index.md) for cross-week retrieval.

1. Kaplan, J., McCandlish, S., Henighan, T., et al. (2020). *Scaling Laws for Neural Language Models*. arXiv:2001.08361. [DOI](https://doi.org/10.48550/arXiv.2001.08361). **Contribution:** fitted model/data/compute scaling relationships; equation constants checked against the primary text.
2. Hoffmann, J., Borgeaud, S., Mensch, A., et al. (2022). *Training Compute-Optimal Large Language Models*. NeurIPS 35. [DOI](https://doi.org/10.48550/arXiv.2203.15556). **Contribution:** joint model and token allocation under training compute constraints.
3. Wenzek, G., Lachaux, M.-A., Conneau, A., et al. (2020). *CCNet: Extracting High Quality Monolingual Datasets from Web Crawl Data*. LREC. [ACL Anthology](https://aclanthology.org/2020.lrec-1.494/). **Contribution:** language identification, deduplication and perplexity-based corpus selection.
4. Raffel, C., Shazeer, N., Roberts, A., et al. (2020). *Exploring the Limits of Transfer Learning with a Unified Text-to-Text Transformer*. JMLR 21(140), 1–67. [Paper](https://jmlr.org/papers/v21/20-074.html). **Contribution:** T5 and the C4 corpus recipe.
5. Penedo, G., Malartic, Q., Hesslow, D., et al. (2023). *The RefinedWeb Dataset for Falcon LLM: Outperforming Curated Corpora with Web Data, and Web Data Only*. NeurIPS 36, Datasets and Benchmarks. [DOI](https://doi.org/10.48550/arXiv.2306.01116). **Contribution:** web extraction/filtering and complementary approximate/exact deduplication.
6. Lee, K., Ippolito, D., Nystrom, A., et al. (2022). *Deduplicating Training Data Makes Language Models Better*. ACL, 8424–8445. [DOI](https://doi.org/10.18653/v1/2022.acl-long.577). **Contribution:** connects duplicate removal to memorisation, data efficiency and evaluation overlap.
7. Broder, A. Z. (1997). *On the Resemblance and Containment of Documents*. Compression and Complexity of Sequences, 21–29. [DOI](https://doi.org/10.1109/SEQUEN.1997.666900). **Contribution:** shingle-based resemblance estimation underlying practical approximate deduplication.

### Appendix A — Reproduce

From `LLM/`: `uv run python 'week 8/codeblocks/01_scaling_and_data.py'`; `uv run python generate_week8_plots.py`. Figure inputs are analytical/synthetic and contain no randomness. PNG hashes are checked across two regenerations in the final verification.

### Appendix B — Knowledge graph

**Upstream:** [Week 7: BART, GPT-2 and T5](../week-7/week-7-notes.md) · [Language-Modelling Objective](../notes/concepts/language-modelling-objective.md) · [Perplexity](../notes/concepts/perplexity.md). **Core:** [Scaling Laws for Language Models](../notes/concepts/w8-scaling-laws.md) · [Training Data Curation](../notes/concepts/w8-data-curation.md). **Revision:** [Week 8 — Exam Revision](week-8-exam-focused-notes.md) · [Week 8 — Models Need Capacity and Good Reading Material](../eli12/week-8-eli12.md) · [Week 8 — Source-linked PYQ Bank](week-8-exam-questions.md).
