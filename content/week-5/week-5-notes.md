---
title: "Week 5: Subword Tokenization and Vocabulary Learning"
week: 5
status: complete
date: 2026-12-02
prev: "[[week-4-notes|Week 4 Notes]]"
map: "[[Knowledge-Map]]"
exam: "[[week-5-exam-focused-notes|Exam-Focused Notes]]"
tags: [llm/week-05, llm/tokenization, llm/nlp]
concepts:
  - "[[w5-byte-pair-encoding]]"
  - "[[w5-wordpiece-scoring]]"
  - "[[w5-unigram-tokenization]]"
---

# Week 5: Subword Tokenization and Vocabulary Learning

**Navigation:** ← [Week 4 Notes](../week-4/week-4-notes.md) · [Knowledge Map](../Knowledge-Map.md) · [Exam-Focused Notes](week-5-exam-focused-notes.md) · [ELI12 Guide](../eli12/week-5-eli12.md)

## Abstract

Tokenization is the mapping from normalized text to a sequence of discrete vocabulary IDs consumed by an embedding table. Character, word, and subword granularities trade vocabulary size, sequence length, open-vocabulary coverage, and statistical reuse differently. Byte-Pair Encoding (BPE) and WordPiece grow a vocabulary by merging adjacent units, but select merges by different objectives: weighted pair frequency versus a likelihood-ratio association score. The Unigram language-model approach instead starts with a large candidate vocabulary, estimates piece probabilities, and prunes candidates while Viterbi decoding finds the highest-likelihood segmentation. These choices change model sequence lengths and embedding/softmax cost, and therefore belong to model design rather than cosmetic text preprocessing.

**Scope:** Ebook physical pages 60–70 (Week 5, Tokenizers, including its practice set). Week 6 begins after this span and is intentionally excluded.

## 1. Tokenization in the model pipeline

The pipeline is text normalization → optional pre-tokenization → subword segmentation → vocabulary lookup → token IDs → embedding vectors. A tokenizer consists of more than a vocabulary: it also includes normalization rules, boundary conventions, and a segmentation algorithm. If token IDs are $z_1,\ldots,z_T\in\{0,\ldots,|V|-1\}$, an embedding table $E\in\mathbb{R}^{|V|\times d}$ maps them to $E[z_t]$. Enlarging $|V|$ therefore increases the embedding table by $d$ parameters per added token; an untied output projection also has a vocabulary-sized dimension.

| Granularity | Vocabulary and length | Main advantage | Main limitation |
|---|---|---|---|
| Character | Tiny vocabulary; long sequences | Compositional coverage of known characters | Long context and weak local semantic units |
| Word | Very large vocabulary; short sequences | Common words are single units | Rare/new words cause OOV or fragmentation policy |
| Subword | Intermediate vocabulary and length | Reuses frequent pieces while composing rare words | Segmentation and vocabulary design are learned choices |

![Vocabulary and sequence length trade-off](assets/01_vocab_sequence_tradeoff.png)

**Figure 1.** *Schematic illustration of the opposing vocabulary-size and token-count tendencies; the coordinates are pedagogical examples, not empirical measurements.*

Subword coverage avoids word-level OOV when the base symbols cover the input. Character-level subword tokenizers can still fail on unseen Unicode characters; byte-level BPE provides coverage of arbitrary valid UTF-8 input bytes, though byte fallback may produce longer token sequences. “No OOV” must therefore name the base alphabet or byte coverage assumption.

### Normalization and pre-tokenization

Normalization may canonicalize case, Unicode forms, or whitespace. Such transformations can be lossy: lowercasing erases distinctions that may matter for names or code. Pre-tokenization divides text into coarse spans (often words and punctuation) before subword learning. Traditional BPE/WordPiece pipelines often rely on these boundaries. SentencePiece can process raw text and encode whitespace with a visible meta-symbol (commonly `▁`), avoiding a language-specific whitespace segmenter.

## 2. Byte-Pair Encoding

### 2.1 Weighted corpus representation

Let a pre-tokenized word type $w$ occur $f(w)$ times. Represent it as a sequence of symbols, commonly characters followed by an end marker `</w>`. The weighted adjacent-pair count is
$$c(a,b)=\sum_w f(w)\,\#\{i:(s_i,s_{i+1})=(a,b)\}.$$
BPE chooses a pair with maximal $c(a,b)$, replaces every occurrence of that adjacent pair in the corpus representation with the concatenated symbol, and repeats. Each new symbol is appended to the vocabulary and its rank/order is recorded. If the initial alphabet has size $|V_0|$ and exactly $M$ merges are retained, then $|V|=|V_0|+M$ (ignoring added control tokens and implementation-specific byte alphabets).

**Tie rule matters.** The objective only says to maximize weighted count. Equal maxima require a deterministic tie policy (for example lexical pair order); different choices can alter later pair counts and merge ranks. A correct trace must show frequencies weighted by occurrence counts, current adjacent-pair counts, and the tie rule.

### 2.2 Worked trace: `the cat sat on the mat`

Attach `</w>` to each word and initialize each word as characters. In `the cat sat on the mat`, pair `(a,t)` occurs in `cat`, `sat`, and `mat`, so its weighted count is 3. Pair `(t,</w>)` also occurs in those same three words, so the first merge has a tie between these pairs. There is no uniquely determined first merge until a tie policy is stated. The executable example uses lexical pair ordering, which selects `(a,t)`; another tie rule could select `(t,</w>)`. This explicit tie prevents claiming a canonical answer when corpus counts alone do not determine one.

### 2.3 Training and inference are different procedures

Training repeatedly selects the currently most frequent adjacent pair over the weighted corpus representation. At inference, the tokenizer does **not** recount corpus frequencies. It applies the learned merge ranks to a new input, choosing available adjacent merges according to those ranks until none apply. Thus the merge list is part of the tokenizer model. A word-end marker prevents boundaries from disappearing; byte-level variants instead encode byte sequences with their own boundary conventions.

![Vocabulary learning objectives](assets/02_tokenizer_objectives.png)

**Figure 2.** *BPE, WordPiece, and Unigram LM differ in their selection objective and vocabulary-growth direction; the diagram is categorical, not a benchmark.*

### 2.4 Executed code: weighted pair counts and one merge

The following transparent reference implementation represents word types as symbol tuples, aggregates pair counts weighted by type frequency, resolves ties lexically, and merges non-overlapping adjacent occurrences left-to-right.

```python
from collections import Counter

corpus = {("t", "h", "e", "</w>"): 2,
          ("c", "a", "t", "</w>"): 1,
          ("s", "a", "t", "</w>"): 1,
          ("o", "n", "</w>"): 1,
          ("m", "a", "t", "</w>"): 1}
pairs = Counter()
for symbols, frequency in corpus.items():
    for a, b in zip(symbols, symbols[1:]):
        pairs[a, b] += frequency
best_count = max(pairs.values())
ties = sorted(pair for pair, count in pairs.items() if count == best_count)
best = ties[0]

def merge(sequence, pair):
    result, i = [], 0
    while i < len(sequence):
        if i + 1 < len(sequence) and tuple(sequence[i:i + 2]) == pair:
            result.append("".join(pair))
            i += 2
        else:
            result.append(sequence[i])
            i += 1
    return tuple(result)

print("max_pair_count:", best_count)
print("tied_pairs:", ties)
print("lexical_tie_choice:", best)
print("the_after_merge:", merge(("t", "h", "e", "</w>"), best))
```

**Actual output** (`uv run python 'week 5/codeblocks/01_bpe_trace.py'`):

```text
max_pair_count: 3
tied_pairs: [('a', 't'), ('t', '</w>')]
lexical_tie_choice: ('a', 't')
the_after_merge: ('t', 'h', 'e', '</w>')
```

The trace establishes that the first merge is not uniquely specified by frequency alone. The pair total counts occurrences over all word tokens, not merely distinct word types. It deliberately demonstrates one tie convention rather than asserting that all BPE implementations choose it.

## 3. WordPiece: likelihood-ratio scoring

WordPiece also grows the vocabulary by merging adjacent pieces, but its usual teaching score is
$$S(a,b)=\frac{c(a,b)}{c(a)c(b)},$$
where $c(a)$ and $c(b)$ are marginal token counts under the current segmentation. The score favors pairs that co-occur more than their marginal frequencies would suggest, rather than simply maximizing raw frequency. Its logarithm is an association measure related to pointwise mutual information, up to normalization conventions. Implementations may use particular count definitions and smoothing; when solving a numerical question, use the formula and counts it supplies.

For instance, a pair with joint count 4 and marginal counts 4 and 4 scores $4/(4\cdot4)=0.25$. A pair with joint count 7 but marginals 10 and 20 scores $7/(10\cdot20)=0.035$. Frequency chooses the latter; this score chooses the former. This illustrates criterion distinction, not an assertion that a complete trained tokenizer is built from this isolated comparison. WordPiece commonly marks continuation pieces with `##`, e.g. `play`, `##ing`; BPE systems use other conventions such as an end-of-word marker.

## 4. Unigram language model and SentencePiece

Given vocabulary $V$ and piece probabilities $p(v)$, a segmentation $x=(v_1,\ldots,v_k)$ of input string $X$ has probability
$$P(x)=\prod_{i=1}^k p(v_i),\qquad x^*=\arg\max_{x\in\mathcal{S}(X)}\sum_{i=1}^k\log p(v_i).$$
Taking logs turns the product into an additive path score. This is not “always choose the fewest pieces”: fewer pieces wins only when the supplied piece probabilities make its summed log score largest. A low probability whole-word token may lose to a more probable multi-piece path.

Training starts from an oversized seed vocabulary, estimates piece probabilities from corpus segmentations (often using EM-style updates), evaluates candidates' contribution to corpus likelihood, and prunes low-value pieces until the target size is reached. At inference, Viterbi dynamic programming finds the best segmentation. Let $D[j]$ be the best log score for prefix $X_{1:j}$; for each vocabulary piece $v$ matching a suffix ending at $j$,
$$D[j]=\max_{v:X_{j-|v|+1:j}=v}\{D[j-|v|]+\log p(v)\},\quad D[0]=0.$$
Store the maximizing predecessor and backtrack from $D[|X|]$ to recover tokens. With a trie, candidate matching can be efficient; the simple bound depends on vocabulary and maximum piece length, so avoid claiming a universal $O(T)$ runtime.

SentencePiece is a tokenizer toolkit, not a synonym for Unigram LM: it supports both Unigram and BPE models. It can treat raw text as the training stream, mapping whitespace to a visible symbol, which is useful for multilingual inputs without reliable whitespace segmentation. Subword regularization can sample alternative segmentations during training; ordinary Viterbi decoding is deterministic for fixed scores and tie rules.

### 4.1 Executed Viterbi example

```python
text = "bad"
logp = {"b": -3.0, "a": -2.0, "d": -3.0, "bad": -7.0}
paths = [("b", "a", "d"), ("bad",)]
for path in paths:
    score = sum(logp[piece] for piece in path)
    print(f"{path}: {score:.1f}")
winner = max(paths, key=lambda path: sum(logp[piece] for piece in path))
print("best:", winner)
```

**Actual output** (`uv run python 'week 5/codeblocks/02_unigram_example.py'`):

```text
('b', 'a', 'd'): -8.0
('bad',): -7.0
best: ('bad',)
```

Because $-7>-8$, the single-piece candidate wins. The number of pieces alone does not determine the Unigram result; the probabilities do.

## 5. Comparison and engineering trade-offs

| Property | BPE | WordPiece | Unigram LM (often via SentencePiece) |
|---|---|---|---|
| Vocabulary direction | Grow from base alphabet | Grow from base alphabet | Seed large and prune |
| Selection objective | Maximum weighted pair count | Likelihood-ratio / association score | Corpus likelihood contribution |
| Segmentation at inference | Ranked greedy merges | Ranked WordPiece procedure | Maximum-score path via Viterbi |
| Typical marker in teaching examples | `</w>` | `##` continuation | `▁` whitespace marker in SentencePiece |
| Pre-tokenization | Commonly required in classic setup | Commonly required | Can operate on raw text |

Larger vocabularies generally reduce token count but enlarge embeddings and vocabulary projections; they also spread training evidence across more types. Smaller vocabularies reduce those parameters but increase sequence length and repeated computation. The balance depends on language coverage, hardware, model dimensions, and training data. No universal optimal vocabulary size follows from the algorithm definitions.

The course ebook's model-family examples are historical and implementation-specific. Tokenizer families change across model versions; do not infer the exact current tokenizer of a named proprietary model without its official tokenizer documentation. Likewise, “SentencePiece” identifies software that can use different training algorithms.

## 6. Common errors to avoid

1. **Counting unique word types instead of weighted token occurrences:** pair counts must multiply each word's within-type pair count by its corpus frequency.
2. **Ignoring ties:** report all maximizers and state the tie rule before tracing subsequent merges.
3. **Recomputing frequency during inference:** inference uses the learned merge order, not the training corpus.
4. **Equating BPE and WordPiece:** their segmentation machinery resembles one another, but merge objectives differ.
5. **Claiming all subword tokenizers eliminate OOV:** coverage depends on base symbols; byte-level handling is a distinct guarantee.
6. **Calling SentencePiece an algorithm:** it is a toolkit; Unigram and BPE are possible model types.
7. **Saying Unigram always selects the fewest pieces:** it selects maximum summed log probability.

## 7. References

- Gage, P. (1994). “A New Algorithm for Data Compression.” *The C Users Journal*, 12(2), 23–38. Foundational BPE compression algorithm; NLP tokenization adapts its iterative pair-merging idea.
- Sennrich, R., Haddow, B., & Birch, A. (2016). “Neural Machine Translation of Rare Words with Subword Units.” *Proceedings of ACL 2016*. https://doi.org/10.18653/v1/P16-1162. Establishes subword units via BPE for rare-word translation.
- Schuster, M. & Nakajima, K. (2012). “Japanese and Korean Voice Search.” *2012 IEEE International Conference on Acoustics, Speech and Signal Processing*. https://doi.org/10.1109/ICASSP.2012.6289079. Describes WordPiece in voice-search systems.
- Kudo, T. (2018). “Subword Regularization: Improving Neural Network Translation Models with Multiple Subword Candidates.” *Proceedings of ACL 2018*. https://doi.org/10.18653/v1/P18-1007. Introduces sampling segmentations to regularize subword models.
- Kudo, T. & Richardson, J. (2018). “SentencePiece: A Simple and Language Independent Subword Tokenizer and Detokenizer for Neural Text Processing.” *Proceedings of EMNLP: System Demonstrations*. https://doi.org/10.18653/v1/D18-2012. Presents language-independent tokenization without language-specific pre-tokenization.

## Reproducibility

From `LLM/`: `uv run python 'week 5/codeblocks/01_bpe_trace.py'`, `uv run python 'week 5/codeblocks/02_unigram_example.py'`, and `uv run python generate_week5_plots.py`.
