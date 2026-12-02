---
title: "Week 7 — Quiz 2 Essential PYQs"
week: 7
status: complete
map: "[[Knowledge-Map]]"
parent: "[[week-7-notes]]"
tags: [llm/week-07, llm/quiz-2, llm/pyq]
---

# Week 7 — Quiz 2 Essential PYQs

**Navigation:** [Quiz 2 study route](../quiz-2-priority-sets.md) · [Full notes](week-7-notes.md) · [Revision sheet](week-7-exam-focused-notes.md) · [Full PYQ bank](week-7-exam-questions.md)

This set contains **20 actual Quiz 2 questions**, selected for coverage of the week’s syllabus and recurring question types. Every entry preserves the original question, any shared passage and source image, plus the bank’s independently derived working. These questions are a study sample, not a promise of exam coverage. Quiz 2 is cumulative from weeks 1 to 8, so revise weeks 1–4 as well. Week 6 has no taught material.

Source-marked responses are extraction evidence; worked answers are derived study aids. Read any qualification beside the answer.

## Coverage and order

| Topic | Selected questions |
| :--- | ---: |
| BART denoising | 3 |
| GPT-2 prompting and zero-shot transfer | 2 |
| Prefix LM and architecture visibility | 3 |
| T5 adaptation and controlled experiments | 5 |
| T5 text-to-text and span corruption | 5 |
| Capped and temperature task mixing | 2 |

Work through the numbered questions below without looking at the answers, then check the reasoning. Related multi-part questions retain their original passages.

## Questions and worked answers

<a id="da5004_2024T1_Q2_NA--q138"></a>

### 1. 2024 T1 Quiz 2 NA, Q138

**Topic:** GPT-2 prompting and zero-shot transfer · **Routing rationale:** Model objective, transfer, or T5 experiment: Suppose we have two decoder-only models, namely Model A and Model B. Assume we have two datasets, one for unsupervised pre-training (Web-Text) and the other for

**Source:** [original extracted question](../sources/exam-papers/da5004_2024T1_Q2_NA.md#q138) · Record `da5004_2024T1_Q2_NA--q138`

**Question ID:** `640653766132`

**Type:** MSQ · **Marks:** 4
**PDF pages:** 5, 6

Suppose we have two decoder-only models, namely Model A and Model B. Assume we have two datasets, one for unsupervised pre-training (Web-Text) and the other for supervised training (text summarization). Model A was trained directly on the training set of the supervised dataset. Model B was trained on the pre-training dataset using the CLM objective. Suppose we want to test the performance of both models on the test set of summarization task. Then choose the correct statements

**Options**

**A.**

Model A can directly be used on the test set

*Source option ID:* `6406532564131`

**B.**

It is possible to use Model B directly on the test set without fine-tuning on the
training set

*Source option ID:* `6406532564132`

**C.**

Model B should be fine-tuned first on the training set and then use the test
set.

*Source option ID:* `6406532564133`

**Source-marked answer (unverified key):**

````text
Model A can directly be used on the test set, It is possible to use Model B directly on the test set without fine-tuning on the training set
````

**Source evidence:** [{"page": 6, "bbox": [22.87, 83.0, 118.27, 100.0], "type": "green source option", "detail": "Option 6406532564131 marked with green color 32768"}, {"page": 6, "bbox": [22.87, 119.0, 118.27, 155.0], "type": "green source option", "detail": "Option 6406532564132 marked with green color 32768"}]

#### Worked answer

**Answer:** A, B

**Reasoning:** A has supervised training and can be evaluated; B can be prompted zero-shot without further updates. Fine-tuning is possible, not necessary.

**Status:** `needs_review`.

**Qualification / unresolved evidence:** C may be read as a recommendation rather than a strict requirement; no guaranteed best performance follows.

---

---

<a id="da5004_2026T1_Q2_NA--q11"></a>

### 2. 2026 T1 Quiz 2 NA, Q11

**Topic:** GPT-2 prompting and zero-shot transfer · **Routing rationale:** Model objective, transfer, or T5 experiment: Consider the concept of Zero-Shot Transfer as popularized by GPT-2. Why might this be preferred over Supervised Fine-Tuning?

**Source:** [original extracted question](../sources/exam-papers/da5004_2026T1_Q2_NA.md#q11) · Record `da5004_2026T1_Q2_NA--q11`

**Question ID:** `6406532040084`

**Type:** MSQ · **Marks:** 3
**PDF pages:** 5

Consider the concept of Zero-Shot Transfer as popularized by GPT-2. Why might this be preferred over Supervised Fine-Tuning?

**Options**

**A.**

It allows the model to handle tasks for which no labeled training data is available.

*Source option ID:* `6406536642464`

**B.**

It always achieves higher accuracy than a fine-tuned SOTA model.

*Source option ID:* `6406536642465`

**C.**

It avoids the need to store a separate specialized model (checkpoint) for every downstream task.

*Source option ID:* `6406536642466`

**D.**

It mimics the human ability to perform tasks based on instructions without needing thousands of examples.

*Source option ID:* `6406536642467`

**Source-marked answer (unverified key):**

````text
It allows the model to handle tasks for which no labeled training data is available.; It avoids the need to store a separate specialized model (checkpoint) for every downstream task.; It mimics the human ability to perform tasks based on instructions without needing thousands of examples.
````

**Source evidence:** [{"page": 5, "bbox": [23.62, 618.6, 119.02, 634.92], "type": "green source option", "detail": "Option A (6406536642464) marked green in portal source."}, {"page": 5, "bbox": [23.62, 676.56, 119.02, 692.88], "type": "green source option", "detail": "Option C (6406536642466) marked green in portal source."}, {"page": 5, "bbox": [23.62, 713.7, 119.02, 730.02], "type": "green source option", "detail": "Option D (6406536642467) marked green in portal source."}]

#### Worked answer

**Answer:** A, C, D

**Reasoning:** Zero-shot prompting can avoid labeled task training data and separate task-specific checkpoints, resembling instruction-following. It does not always outperform fine-tuned systems.

**Status:** `derived`.

---

---

<a id="da5004_2024T1_Q2_NA--q140"></a>

### 3. 2024 T1 Quiz 2 NA, Q140

**Topic:** BART denoising · **Routing rationale:** Model objective, transfer, or T5 experiment: Which of the following models uses a form of denoising objective for pre-training?

**Source:** [original extracted question](../sources/exam-papers/da5004_2024T1_Q2_NA.md#q140) · Record `da5004_2024T1_Q2_NA--q140`

**Question ID:** `640653766133`

**Type:** MSQ · **Marks:** 3
**PDF pages:** 7

Which of the following models uses a form of denoising objective for pre-training?

**Options**

**A.**

BERT

*Source option ID:* `6406532564134`

**B.**

GPT-1 and GPT-2

*Source option ID:* `6406532564135`

**C.**

BART

*Source option ID:* `6406532564136`

**D.**

T5

*Source option ID:* `6406532564137`

**Source-marked answer (unverified key):**

````text
BERT, BART, T5
````

**Source evidence:** [{"page": 7, "bbox": [22.87, 526.0, 118.27, 543.0], "type": "green source option", "detail": "Option 6406532564134 marked with green color 32768"}, {"page": 7, "bbox": [22.87, 598.0, 118.27, 615.0], "type": "green source option", "detail": "Option 6406532564136 marked with green color 32768"}, {"page": 7, "bbox": [22.87, 634.0, 118.27, 651.0], "type": "green source option", "detail": "Option 6406532564137 marked with green color 32768"}]

#### Worked answer

**Answer:** A, C, D

**Reasoning:** BERT masking, BART reconstruction and T5 span corruption are denoising forms; GPT-1/2 use causal next-token prediction.

**Status:** `derived`.

---

---

<a id="da5004_2025T3_Q2_NA--q124"></a>

### 4. 2025 T3 Quiz 2 NA, Q124

**Topic:** BART denoising · **Routing rationale:** Model objective, transfer, or T5 experiment: BART is an encoder-decoder model. During its denoising pre-training, what is fed as input to the decoder?

**Source:** [original extracted question](../sources/exam-papers/da5004_2025T3_Q2_NA.md#q124) · Record `da5004_2025T3_Q2_NA--q124`

**Question ID:** `6406531815716`

**Type:** MCQ · **Marks:** 2
**PDF pages:** 12

BART is an encoder-decoder model. During its denoising pre-training, what is fed as input to the decoder?

**Options**

**A.**

The corrupted text from the encoder.

*Source option ID:* `6406535903060`

**B.**

The original, uncorrupted text (shifted right by one token).

*Source option ID:* `6406535903061`

**C.**

A sequence of [MASK] tokens, one for each original word.

*Source option ID:* `6406535903062`

**D.**

Nothing; the decoder starts with only the < s > token.

*Source option ID:* `6406535903063`

**Source-marked answer (unverified key):**

````text
The original, uncorrupted text (shifted right by one token).
````

**Source evidence:** [{"page": 12, "bbox": [23.62, 295.48, 131.02, 311.8], "type": "marked-options", "detail": "Green checkmark option 6406535903061"}]

#### Worked answer

**Answer:** B

**Reasoning:** Teacher forcing feeds the clean target shifted right to the causal decoder; encoder outputs enter through cross-attention.

**Status:** `derived`.

---

---

<a id="da5004_2026T2_Q2_NA--q13"></a>

### 5. 2026 T2 Quiz 2 NA, Q13

**Topic:** BART denoising · **Routing rationale:** Model objective, transfer, or T5 experiment: In the context of the BART (Bidirectional AutoRegressive Transformer) architecture, how does the model handle corrupted input sequences compared to its output?

**Source:** [original extracted question](../sources/exam-papers/da5004_2026T2_Q2_NA.md#q13) · Record `da5004_2026T2_Q2_NA--q13`

**Question ID:** `6406532197557`

**Type:** Multiple Choice Question · **Marks:** 3
**PDF pages:** 7

In the context of the BART (Bidirectional AutoRegressive Transformer) architecture, how does the model handle corrupted input sequences compared to its output?

**Options**

**A.**

The decoder ignores the encoder output and performs standard causal
language modeling.

*Source option ID:* `6406537135127`

**B.**

The encoder processes the original sequence and the decoder predicts the
corrupted tokens.

*Source option ID:* `6406537135128`

**C.**

The encoder processes the corrupted sequence and the decoder predicts the
entire original sequence.

*Source option ID:* `6406537135129`

**D.**

Both the encoder and decoder process the corrupted sequence to calculate
masked loss.

*Source option ID:* `6406537135130`

**Source-marked answer (unverified key):**

````text
C
````

**Source evidence:** [{"page": 7, "bbox": [23.6200008392334, 339.9440002441406, 119.01998901367188, 356.2640075683594], "type": "green source option", "detail": "Source option 6406537135129 rendered in green font indicating correct option"}]

#### Worked answer

**Answer:** C

**Reasoning:** BART’s encoder consumes corrupted input; its decoder predicts the full clean original sequence.

**Status:** `derived`.

---

---

<a id="da5004_2025T2_Q2_NA--q272"></a>

### 6. 2025 T2 Quiz 2 NA, Q272

**Topic:** T5 adaptation and controlled experiments · **Routing rationale:** Model objective, transfer, or T5 experiment: What is the primary advantage of T5’s text-to-text approach for transfer learning in NLP?

**Source:** [original extracted question](../sources/exam-papers/da5004_2025T2_Q2_NA.md#q272) · Record `da5004_2025T2_Q2_NA--q272`

**Question ID:** `6406531326575`

**Type:** MCQ · **Marks:** 2
**PDF pages:** 2, 3

What is the primary advantage of T5’s text-to-text approach for transfer learning in NLP?

**Options**

**A.**

It reduces the computational cost of training models significantly.

*Source option ID:* `6406534441563`

**B.**

It allows a single model and architecture to be applied to a wide variety of NLP
tasks without modification.

*Source option ID:* `6406534441564`

**C.**

It guarantees optimal performance on all tasks without fine-tuning.

*Source option ID:* `6406534441565`

**D.**

It eliminates the need for any pre-training data.

*Source option ID:* `6406534441566`

**Source-marked answer (unverified key):**

````text
It allows a single model and architecture to be applied to a wide variety of NLP
tasks without modification.
````

**Source evidence:** [{"page": 3, "bbox": [23.62, 76.96, 131.02, 93.28], "type": "marked-options", "detail": "Green checkmark option 6406534441564"}]

#### Worked answer

**Answer:** B

**Reasoning:** The common text input/output interface permits one architecture to express many tasks; it guarantees neither cheap training nor optimal performance without adaptation.

**Status:** `derived`.

---

---

<a id="da5004_2026T1_Q2_NA--q5"></a>

### 7. 2026 T1 Quiz 2 NA, Q5

**Topic:** T5 adaptation and controlled experiments · **Routing rationale:** Model objective, transfer, or T5 experiment: In the T5 (Text-to-Text Transfer Transformer) framework, every NLP task is cast as a text generation problem. If you use T5 for a Semantic Textual Similarity (S

**Source:** [original extracted question](../sources/exam-papers/da5004_2026T1_Q2_NA.md#q5) · Record `da5004_2026T1_Q2_NA--q5`

**Question ID:** `6406532040081`

**Type:** MCQ · **Marks:** 2
**PDF pages:** 3

In the T5 (Text-to-Text Transfer Transformer) framework, every NLP task is cast as a text generation problem.
If you use T5 for a Semantic Textual Similarity (STS-B) task, where the goal is to predict a similarity score (e.g., 3.8) between two sentences, how does the model output this score?

**Options**

**A.**

It outputs a single scalar value from a regression head on top of the encoder.

*Source option ID:* `6406536642452`

**B.**

It generates the string "3.8" token-by-token using the decoder.

*Source option ID:* `6406536642453`

**C.**

It outputs a class label corresponding to a bucketed score range (e.g., "High Similarity").

*Source option ID:* `6406536642454`

**D.**

T5 cannot be used for regression tasks like STS-B.

*Source option ID:* `6406536642455`

**Source-marked answer (unverified key):**

````text
It generates the string "3.8" token-by-token using the decoder.
````

**Source evidence:** [{"page": 3, "bbox": [23.62, 617.15, 119.02, 633.47], "type": "green source option", "detail": "Option B (6406536642453) marked green in portal source."}]

#### Worked answer

**Answer:** B

**Reasoning:** The decoder generates the score as text, for example the string 3.8, rather than requiring a scalar regression head.

**Status:** `derived`.

---

---

<a id="da5004_2026T2_Q2_NA--q12"></a>

### 8. 2026 T2 Quiz 2 NA, Q12

**Topic:** T5 adaptation and controlled experiments · **Routing rationale:** Model objective, transfer, or T5 experiment: Consider the T5 "text-to-text" paradigm. How does the model process fundamentally different tasks such as Semantic Similarity (continuous regression) and Sentim

**Source:** [original extracted question](../sources/exam-papers/da5004_2026T2_Q2_NA.md#q12) · Record `da5004_2026T2_Q2_NA--q12`

**Question ID:** `6406532197555`

**Type:** Multiple Choice Question · **Marks:** 3
**PDF pages:** 6, 7

Consider the T5 "text-to-text" paradigm. How does the model process fundamentally different tasks such as Semantic Similarity (continuous regression) and Sentiment Analysis (discrete classification) during the fine-tuning phase?

**Options**

**A.**

The model uses the encoder to output the regression score and decoder for
the classification tokens switching based on the input prompt.

*Source option ID:* `6406537135119`

**B.**

The decoder part of the model is appended with separate prediction heads for
regression and classification which are updated based on Mean Squared Error and Cross-Entropy
respectively.

*Source option ID:* `6406537135120`

**C.**

The model treats both tasks as sequence generation objectives with task-
specific prefix added in the input and all output is generated as strings.

*Source option ID:* `6406537135121`

**D.**

None of these.

*Source option ID:* `6406537135122`

**Source-marked answer (unverified key):**

````text
C
````

**Source evidence:** [{"page": 7, "bbox": [23.6200008392334, 70.96402740478516, 119.01998901367188, 87.28402709960938], "type": "green source option", "detail": "Source option 6406537135121 rendered in green font indicating correct option"}]

#### Worked answer

**Answer:** C

**Reasoning:** Both scores and class labels are represented as text, and the task is specified in the input prefix.

**Status:** `derived`.

---

---

<a id="da5004_2025T2_Q2_NA--q273"></a>

### 9. 2025 T2 Quiz 2 NA, Q273

**Topic:** T5 text-to-text and span corruption · **Routing rationale:** Model objective, transfer, or T5 experiment: What is the format of output the T5 model is expected to generate during its span-corruption pretraining?

**Source:** [original extracted question](../sources/exam-papers/da5004_2025T2_Q2_NA.md#q273) · Record `da5004_2025T2_Q2_NA--q273`

**Question ID:** `6406531326576`

**Type:** MCQ · **Marks:** 2
**PDF pages:** 3

What is the format of output the T5 model is expected to generate during its span-corruption
pretraining?

**Options**

**A.**

A sentence with masked tokens filled in

![Option A: A sentence with masked tokens filled in](../sources/exam-papers/assets/da5004_2025T2_Q2_NA/q273-q273-option-a-01-p003.png)


*Source option ID:* `6406534441567`

**B.**

A concatenation of masked spans in order, each preceded by the corresponding sentinel token

![Option B: A concatenation of masked spans in order, each preceded by the corresponding sentinel token](../sources/exam-papers/assets/da5004_2025T2_Q2_NA/q273-q273-option-b-01-p003.png)


*Source option ID:* `6406534441568`

**C.**

A binary classification of whether the span was masked correctly

![Option C: A binary classification of whether the span was masked correctly](../sources/exam-papers/assets/da5004_2025T2_Q2_NA/q273-q273-option-c-01-p003.png)


*Source option ID:* `6406534441569`

**D.**

A sequence of original and corrupted spans separated by <mask\>

![Option D: A sequence of original and corrupted spans separated by <mask\>](../sources/exam-papers/assets/da5004_2025T2_Q2_NA/q273-q273-option-d-01-p003.png)


*Source option ID:* `6406534441570`

**Source-marked answer (unverified key):**

````text
A concatenation of masked spans in order, each preceded by the corresponding sentinel token
````

**Source evidence:** [{"page": 3, "bbox": [23.62, 362.48, 131.02, 378.8], "type": "marked-options", "detail": "Green checkmark option 6406534441568"}]

#### Worked answer

**Answer:** B

**Reasoning:** The decoder generates missing spans in source order, each introduced by its corresponding sentinel; a terminal sentinel may follow.

**Status:** `derived`.

---

---

<a id="da5004_2025T3_Q2_NA--q121"></a>

### 10. 2025 T3 Quiz 2 NA, Q121

**Topic:** T5 text-to-text and span corruption · **Routing rationale:** Model objective, transfer, or T5 experiment: Which of the following statements best describes the fundamental difference between the unsupervised pre-training objective used in T5 (span corruption) and its

**Source:** [original extracted question](../sources/exam-papers/da5004_2025T3_Q2_NA.md#q121) · Record `da5004_2025T3_Q2_NA--q121`

**Question ID:** `6406531815713`

**Type:** MCQ · **Marks:** 2
**PDF pages:** 10

Which of the following statements best describes the fundamental difference between the unsupervised pre-training objective used in T5 (span corruption) and its supervised fine-tuning objectives such as translation or summarization?

**Options**

**A.**

The pre-training objective is a denoising task, while the fine-tuning objective is a Causal Language Model (CLM) task.

*Source option ID:* `6406535903048`

**B.**

There is no fundamental difference; both are treated as "text-to-text" tasks, where the model is trained to generate a target sequence given an input sequence.

*Source option ID:* `6406535903049`

**C.**

The pre-training objective trains the model to fill in [MASK] tokens, while the fine-tuning objective trains the model to generate text from a [CLS] token.

*Source option ID:* `6406535903050`

**D.**

The pre-training objective trains the entire encoder-decoder, while the fine-tuning objective freezes the encoder and only trains the decoder.

*Source option ID:* `6406535903051`

**Source-marked answer (unverified key):**

````text
There is no fundamental difference; both are treated as "text-to-text" tasks, where the model is trained to generate a target sequence given an input sequence.
````

**Source evidence:** [{"page": 10, "bbox": [23.62, 685.75, 131.02, 702.07], "type": "marked-options", "detail": "Green checkmark option 6406535903049"}]

#### Worked answer

**Answer:** B

**Reasoning:** Both use conditional text generation with autoregressive decoder loss; their input and target distributions differ (corruption versus supervised task pairs).

**Status:** `derived`.

---

---

<a id="da5004_2025T3_Q2_NA--q122"></a>

### 11. 2025 T3 Quiz 2 NA, Q122

**Topic:** T5 text-to-text and span corruption · **Routing rationale:** Model objective, transfer, or T5 experiment: An original document is: "The quick brown fox jumps over the lazy dog." A corrupted input for pre-training is: "The quick &lt;X&gt; fox &lt;Y&gt; over the lazy dog." What i

**Source:** [original extracted question](../sources/exam-papers/da5004_2025T3_Q2_NA.md#q122) · Record `da5004_2025T3_Q2_NA--q122`

**Question ID:** `6406531815714`

**Type:** MCQ · **Marks:** 2
**PDF pages:** 11

An original document is:
"The quick brown fox jumps over the lazy dog."

A corrupted input for pre-training is:
"The quick &lt;X&gt; fox &lt;Y&gt; over the lazy dog."

Assuming a T5-style Span Corruption, what is the target output for pre-training?

![Question 122 corrupted document input and target output problem](../sources/exam-papers/assets/da5004_2025T3_Q2_NA/q122-q122-stem-01-p011.png)


**Options**

**A.**

brown jumps

![Option A: brown jumps](../sources/exam-papers/assets/da5004_2025T3_Q2_NA/q122-q122-option-a-01-p011.png)


*Source option ID:* `6406535903052`

**B.**

The quick brown fox jumps over the lazy dog.

![Option B: The quick brown fox jumps over the lazy dog.](../sources/exam-papers/assets/da5004_2025T3_Q2_NA/q122-q122-option-b-01-p011.png)


*Source option ID:* `6406535903053`

**C.**

&lt;X&gt; brown &lt;Y&gt; jumps &lt;Z&gt;

![Option C: &lt;X&gt; brown &lt;Y&gt; jumps &lt;Z&gt;](../sources/exam-papers/assets/da5004_2025T3_Q2_NA/q122-q122-option-c-01-p011.png)


*Source option ID:* `6406535903054`

**D.**

brown &lt;X&gt; jumps &lt;Y&gt;

![Option D: brown &lt;X&gt; jumps &lt;Y&gt;](../sources/exam-papers/assets/da5004_2025T3_Q2_NA/q122-q122-option-d-01-p011.png)


*Source option ID:* `6406535903055`

**Source-marked answer (unverified key):**

````text
<X> brown <Y> jumps <Z>
````

**Source evidence:** [{"page": 11, "bbox": [23.62, 402.07, 131.02, 418.39], "type": "marked-options", "detail": "Green checkmark option 6406535903054"}]

> Editorial correction: Assuming a T5-style Span Corruption, what is the target output for pre-training? Evidence: q122-q122-stem-01-p011.png explicitly specifies T5-style Span Corruption; independently inspected during Week 7 answer review.

#### Worked answer

**Answer:** C

**Reasoning:** The source image explicitly specifies T5-style span corruption. The removed words brown and jumps follow their corresponding sentinels, then the terminal marker.

**Status:** `derived`.

---

---

<a id="da5004_2024T3_Q2_NA--q150"></a>

### 12. 2024 T3 Quiz 2 NA, Q150

**Topic:** T5 text-to-text and span corruption · **Routing rationale:** Model objective, transfer, or T5 experiment: The strikeout words in the passage given below denote the words to be dropped from the original sentence. “Metacognition ~~is an awareness~~ of one’s thought pr

**Source:** [original extracted question](../sources/exam-papers/da5004_2024T3_Q2_NA.md#q150) · Record `da5004_2024T3_Q2_NA--q150`

**Question ID:** `6406531030020`

**Type:** MSQ · **Marks:** 4
**PDF pages:** 8

The strikeout words in the passage given below denote the words to be dropped from the original sentence.

“Metacognition ~~is an awareness~~ of one’s thought processes and an understanding of the patterns behind them. The term comes from the root word meta, meaning "beyond", or "on top of". Metacognition ~~can take many forms~~, such as reflecting on one’s ways of thinking, and knowing when and how oneself and others use ~~particular strategies~~ for problem-solving. There are generally two components of metacognition: cognitive conceptions ~~and cognitive regulation~~ system.”

Which of the following represents the correct target sequence, with sentinel tokens, to the baseline model (according to T5 study) that uses the pre-training denoising objective? The characters inside the square brackets are the sentinel tokens and [z] represents the end of the sentinel token in a sentence

![Question 150 passage showing strikeout target words for T5 sentinel token denoising objective](../sources/exam-papers/assets/da5004_2024T3_Q2_NA/q150-q150-stem-01-p008.png)


**Options**

**A.**

[v] is an awareness [w] can take many forms [x] particular strategies [y] and
cognitive regulation

*Source option ID:* `6406533484134`

*Label added for presentation.*

**B.**

[v] is an awareness [w] can take many forms [x] particular strategies [y] and
cognitive regulation [z]

*Source option ID:* `6406533484135`

*Label added for presentation.*

**C.**

[v] is an awareness [w] can take many forms [x] and cognitive regulation [y]
particular strategies

*Source option ID:* `6406533484136`

*Label added for presentation.*

**D.**

[v] is an awareness [w] particular strategies [x] can take many forms [y] and
cognitive regulation

*Source option ID:* `6406533484137`

*Label added for presentation.*

**E.**

[a] is an awareness [b] can take many forms [c] particular strategies [d] and
cognitive regulation

*Source option ID:* `6406533484138`

*Label added for presentation.*

**F.**

[a] is an awareness [b] can take many forms [c] particular strategies [d] and
cognitive regulation[z]

*Source option ID:* `6406533484139`

*Label added for presentation.*

**G.**

[a] is an awareness [b] can take many forms [c] and cognitive regulation

*Source option ID:* `6406533484140`

*Label added for presentation.*

**H.**

None of these.

*Source option ID:* `6406533484141`

*Label added for presentation.*

**Source-marked answer (unverified key):**

````text
[v] is an awareness [w] can take many forms [x] particular strategies [y] and cognitive regulation [z] / [a] is an awareness [b] can take many forms [c] particular strategies [d] and cognitive regulation[z]
````

**Source evidence:** [{"page": 8, "bbox": [23.62, 558.84, 119.02, 723.72], "type": "green source option", "detail": "Options 6406533484135 and 6406533484139 marked in green font (color 32768)"}]

#### Worked answer

**Answer:** B, F

**Reasoning:** The four dropped spans are emitted in original order, each preceded by a distinct sentinel, then the designated final [z]; B and F differ only in names.

**Status:** `derived`.

---

---

<a id="da5004_2025T3_Q2_NA--q123"></a>

### 13. 2025 T3 Quiz 2 NA, Q123

**Topic:** Prefix LM and architecture visibility · **Routing rationale:** Tests Prefix LM and architecture visibility within the ebook scope for Week 7.

**Source:** [original extracted question](../sources/exam-papers/da5004_2025T3_Q2_NA.md#q123) · Record `da5004_2025T3_Q2_NA--q123`

**Question ID:** `6406531815715`

**Type:** MCQ · **Marks:** 2
**PDF pages:** 11, 12

A Transformer model is designed to handle both understanding and generation tasks. When given the input sequence $[A, B, C, D, E]$, its attention mask allows the following:

• When processing $A$ or $B$, the model can see both $A$ and $B$.
• When processing $C$, the model can see $A, B$ and $C$ but not $D, E$.

This attention scheme is the defining characteristic of which training objective?

**Options**

**A.**

Causal Language Modeling (CLM)

*Source option ID:* `6406535903056`

**B.**

Masked Language Modeling (MLM)

*Source option ID:* `6406535903057`

**C.**

Denoising Objective (like BART)

*Source option ID:* `6406535903058`

**D.**

Prefix Language Modeling (Prefix-LM)

*Source option ID:* `6406535903059`

**Source-marked answer (unverified key):**

````text
Prefix Language Modeling (Prefix-LM)
````

**Source evidence:** [{"page": 12, "bbox": [23.62, 59.14, 131.02, 75.46], "type": "marked-options", "detail": "Green checkmark option 6406535903059"}]

#### Worked answer

**Answer:** D

**Reasoning:** A and B attend bidirectionally within the prefix; C attends to the prefix and itself but not later positions. This is the prefix-LM pattern.

**Status:** `derived`.

---

---

<a id="da5004_2024T3_Q2_NA--q151"></a>

### 14. 2024 T3 Quiz 2 NA, Q151

**Topic:** Prefix LM and architecture visibility · **Routing rationale:** Model objective, transfer, or T5 experiment: Suppose you are working on prefix language modeling. The sequence length is 32 and the first two tokens represent the task specific prefix. How many non-infinit

**Source:** [original extracted question](../sources/exam-papers/da5004_2024T3_Q2_NA.md#q151) · Record `da5004_2024T3_Q2_NA--q151`

#### Shared passage

**Question ID:** `6406531030008`

**Type:** General Note
**PDF pages:** 2

General Note:

• If you find the given information is insufficient in any of the Numerical Answer Type (NAT)
questions, enter -1 as the answer.

• In all your calculations, take at least two digits. For example, if the intermediate result is
1.860875, then take it as 1.86 to the next step.

![General Note calculation instructions and evaluation conditions for Numerical Answer Type (NAT) questions](../sources/exam-papers/assets/da5004_2024T3_Q2_NA/q139-ctx-139-stem-01-p002.png)



**Question ID:** `6406531030021`

**Type:** SA · **Marks:** 3
**PDF pages:** 9


Suppose you are working on prefix language modeling. The sequence length is 32 and the first
two tokens represent the task specific prefix. How many non-infinity elements are there in the
mask for computing attention scores?

**Source-marked answer (unverified key):**

````text
529
````

**Source evidence:** [{"page": 9, "bbox": [22.87, 300.0, 100.0, 320.0], "type": "explicit field", "detail": "Possible Answers: 529"}]

#### Worked answer

**Answer:** 529

**Reasoning:** A standard 32-position causal mask has 32×33/2=528 finite cells; two bidirectional prefix tokens add one cell, totaling 529.

**Status:** `derived`.

---

---

<a id="da5004_2025T1_Q2_NA--q129"></a>

### 15. 2025 T1 Quiz 2 NA, Q129

**Topic:** Prefix LM and architecture visibility · **Routing rationale:** Model objective, transfer, or T5 experiment: Suppose you are working on prefix language modeling. The sequence length is 64 and the first 3 tokens represent the task specific prefix. How many non-infinity

**Source:** [original extracted question](../sources/exam-papers/da5004_2025T1_Q2_NA.md#q129) · Record `da5004_2025T1_Q2_NA--q129`

#### Shared passage

**Question ID:** `6406531172695`

**Type:** General Note
**PDF pages:** 1, 2

General Note:

• If you find the given information is insufficient in any of the Numerical Answer Type (NAT) questions, enter -1 as the answer.
• In all your calculations, take at least two digits. For example, if the intermediate result is 1.860875, then take it as 1.86 to the next step.

![Question 118 General Note calculation instructions and NAT insufficiency guidelines](../sources/exam-papers/assets/da5004_2025T1_Q2_NA/q118-ctx-118-stem-01-p002.png)



**Question ID:** `6406531172706`

**Type:** SA · **Marks:** 3
**PDF pages:** 7


Suppose you are working on prefix language modeling. The sequence length is 64 and the first 3 tokens represent the task specific prefix. How many non-infinity elements are there in the mask for computing attention scores?

![Question 129 prompt: prefix language modeling sequence length and non-infinity elements in attention mask](../sources/exam-papers/assets/da5004_2025T1_Q2_NA/q129-q129-stem-01-p007.png)


**Source-marked answer (unverified key):**

````text
2115
````

**Source evidence:** [{"page": 7, "bbox": [22.87, 488.19, 53.7, 506.55], "type": "explicit field", "detail": "Possible Answers: 2115"}]

#### Worked answer

**Answer:** 2083

**Reasoning:** 64×65/2=2080 causal cells; a bidirectional 3-token prefix adds 3×2/2=3, totaling 2083.

**Status:** `derived`.

---

---

<a id="da5004_2025T2_Q2_NA--q279"></a>

### 16. 2025 T2 Quiz 2 NA, Q279

**Topic:** Capped and temperature task mixing · **Routing rationale:** Tests Capped and temperature task mixing within the ebook scope for Week 7.

**Source:** [original extracted question](../sources/exam-papers/da5004_2025T2_Q2_NA.md#q279) · Record `da5004_2025T2_Q2_NA--q279`

**Question ID:** `6406531326581`

**Type:** SA · **Marks:** 2
**PDF pages:** 6, 7

In multi-task pretraining, tasks are sampled according to the Proportional Mixing Strategy:

$$r_m = \frac{\min(e_m, K)}{\sum_{n=1}^N \min(e_n, K)}$$

where:
- $e_m$ is the original number of examples in task $m$,
- Say we have $N$ tasks and original number of samples in each task is $e_n$ where $n \in \{1, 2, \dots, N\}$
- $K$ is the cap applied to all datasets.

Suppose you have two tasks:
- Task A: $e_1 = 10,000$
- Task B: $e_2 = 1,000,000$

What is the largest value of $K$ such that neither task has a sampling probability more than 50% (i.e. $\le 0.5$)?

![Multi-task pretraining Proportional Mixing Strategy mathematical formulation and problem](../sources/exam-papers/assets/da5004_2025T2_Q2_NA/q279-q279-stem-01-p006.png)


**Source-marked answer (unverified key):**

````text
10000
````

**Source evidence:** [{"page": 7, "bbox": [22.9, 113.4, 132.2, 151.0], "type": "numeric-answer", "detail": "Possible Answers : 10000"}]

#### Worked answer

**Answer:** 10000

**Reasoning:** With two probabilities each at most 0.5, both must equal 0.5. Thus min(10000,K)=min(1000000,K), which holds for positive K≤10000; the largest is 10000.

**Status:** `derived`.

---

---

<a id="da5004_2026T1_Q2_NA--q6"></a>

### 17. 2026 T1 Quiz 2 NA, Q6

**Topic:** Capped and temperature task mixing · **Routing rationale:** Tests Capped and temperature task mixing within the ebook scope for Week 7.

**Source:** [original extracted question](../sources/exam-papers/da5004_2026T1_Q2_NA.md#q6) · Record `da5004_2026T1_Q2_NA--q6`

**Question ID:** `6406532040082`

**Type:** MCQ · **Marks:** 2
**PDF pages:** 3, 4

When using Temperature Sampling to mix datasets from different tasks during multi-task pre-training, let $r_m$ be the probability of sampling a task $m$. The formula involves raising the

![Source temperature-sampling stem and mathematical symbols, page 3](../sources/exam-papers/assets/da5004_2026T1_Q2_NA/q6-stem-p003.png)


proportion to the power of $1/T$.
If we set the temperature $T \to \infty$ (a very large value), what happens to the sampling distribution across tasks?

![Source temperature-sampling stem and mathematical symbols, page 4](../sources/exam-papers/assets/da5004_2026T1_Q2_NA/q6-stem-p004.png)


**Options**

**A.**

The model trains almost exclusively on the largest dataset (highest resource task).

*Source option ID:* `6406536642456`

**B.**

The sampling distribution approaches a uniform distribution, where all tasks (large and small) are sampled with nearly equal probability.

*Source option ID:* `6406536642457`

**C.**

The model trains almost exclusively on the smallest dataset (lowest resource task).

*Source option ID:* `6406536642458`

**D.**

The sampling distribution remains proportional to the original dataset sizes.

*Source option ID:* `6406536642459`

**Source-marked answer (unverified key):**

````text
The sampling distribution approaches a uniform distribution, where all tasks (large and small) are sampled with nearly equal probability.
````

**Source evidence:** [{"page": 4, "bbox": [23.62, 148.28, 119.02, 164.6], "type": "green source option", "detail": "Option B (6406536642457) marked green in portal source."}]

#### Worked answer

**Answer:** B

**Reasoning:** For positive task probabilities q_i, q_i^(1/T) tends to 1 as T grows, so normalization yields a uniform distribution over tasks.

**Status:** `needs_review`.

**Qualification / unresolved evidence:** Tasks with zero base weight remain excluded.

---

---

<a id="da5004_2025T1_Q2_NA--q124"></a>

### 18. 2025 T1 Quiz 2 NA, Q124

**Topic:** T5 adaptation and controlled experiments · **Routing rationale:** Model objective, transfer, or T5 experiment: Suppose the T5 base model has to be fine tuned with gradual unfreezing. First layer of the encoder takes the input in appropriate format. Gradual unfreezing is

**Source:** [original extracted question](../sources/exam-papers/da5004_2025T1_Q2_NA.md#q124) · Record `da5004_2025T1_Q2_NA--q124`

#### Shared passage

**Question ID:** `6406531172695`

**Type:** General Note
**PDF pages:** 1, 2

General Note:

• If you find the given information is insufficient in any of the Numerical Answer Type (NAT) questions, enter -1 as the answer.
• In all your calculations, take at least two digits. For example, if the intermediate result is 1.860875, then take it as 1.86 to the next step.

![Question 118 General Note calculation instructions and NAT insufficiency guidelines](../sources/exam-papers/assets/da5004_2025T1_Q2_NA/q118-ctx-118-stem-01-p002.png)



**Question ID:** `6406531172701`

**Type:** MSQ · **Marks:** 3
**PDF pages:** 4


Suppose the T5 base model has to be fine tuned with gradual unfreezing. First layer of the
encoder takes the input in appropriate format. Gradual unfreezing is divided in 12 (i.e. no. of
layers) phases.

Choose the correct statements:

**Options**

**A.**

In the first phase, weights of only the last layer of encoder and decoder (both) are unfrozen.

*Source option ID:* `6406533952694`

*Label added for presentation.*

**B.**

In the first phase, weights of only the last layer of decoder only are unfrozen.

*Source option ID:* `6406533952695`

*Label added for presentation.*

**C.**

In the first phase, weights of only the last layer of encoder only are unfrozen.

*Source option ID:* `6406533952696`

*Label added for presentation.*

**D.**

In the second phase, weights of only the second last layer of encoder and decoder (both) are unfrozen.

*Source option ID:* `6406533952697`

*Label added for presentation.*

**E.**

In the second phase, weights of the last two layers of encoder and decoder (both) are unfrozen.

*Source option ID:* `6406533952698`

*Label added for presentation.*

**F.**

In the first phase, weights of only the first layer of encoder and decoder (both) are unfrozen.

*Source option ID:* `6406533952699`

*Label added for presentation.*

**Source-marked answer (unverified key):**

````text
In the first phase, weights of only the last layer of encoder and decoder (both) are unfrozen.; In the second phase, weights of only the second last layer of encoder and decoder (both) are unfrozen.
````

**Source evidence:** [{"page": 4, "bbox": [23.62, 622.29, 119.02, 638.61], "type": "green source option", "detail": "Green marked option 6406533952694 (A)"}, {"page": 4, "bbox": [23.62, 701.07, 119.02, 717.39], "type": "green source option", "detail": "Green marked option 6406533952697 (D)"}]

#### Worked answer

**Answer:** A, E

**Reasoning:** In the stated T5 schedule, progressively unfreeze top encoder and decoder layers together; first the top pair, then retain them unfrozen and add the second pair.

**Status:** `needs_review`.

**Qualification / unresolved evidence:** Gradual unfreezing has other valid schedules; this answer assumes the lecture schedule.

---

---

<a id="da5004_2026T2_Q2_NA--q15"></a>

### 19. 2026 T2 Quiz 2 NA, Q15

**Topic:** T5 adaptation and controlled experiments · **Routing rationale:** Model objective, transfer, or T5 experiment: Which of the following describes the 'Adapter Layers' fine-tuning strategy?

**Source:** [original extracted question](../sources/exam-papers/da5004_2026T2_Q2_NA.md#q15) · Record `da5004_2026T2_Q2_NA--q15`

**Question ID:** `6406532197559`

**Type:** Multiple Choice Question · **Marks:** 3
**PDF pages:** 7, 8

Which of the following describes the 'Adapter Layers' fine-tuning strategy?

**Options**

**A.**

Randomly freezing 50% of the attention heads in each layer during training.

*Source option ID:* `6406537135135`

**B.**

Adding small dense-ReLU-dense blocks after FFN layers and updating only
those and Layer Norm parameters.

*Source option ID:* `6406537135136`

**C.**

Updating all parameters in the model but using a much smaller learning rate.

*Source option ID:* `6406537135137`

**D.**

Increasing the dimension $d_{\text{model}}$ of the existing Feed-Forward networks.

![Question 15 Option D: increasing the dimension d_model of the existing Feed-Forward networks](../sources/exam-papers/assets/da5004_2026T2_Q2_NA/q15-q15-option-d-01-p008.png)


*Source option ID:* `6406537135138`

**Source-marked answer (unverified key):**

````text
B
````

**Source evidence:** [{"page": 7, "bbox": [23.6200008392334, 775.4840087890625, 119.01998901367188, 791.8040161132812], "type": "green source option", "detail": "Source option 6406537135136 rendered in green font indicating correct option"}]

#### Worked answer

**Answer:** B

**Reasoning:** A small dense–ReLU–dense bottleneck is inserted after FFN layers, with adapters and layer normalization trained in this described setup.

**Status:** `needs_review`.

**Qualification / unresolved evidence:** Other adapter variants can also train other components or use different placement.

---

---

<a id="da5004_2026T1_Q2_NA--q10"></a>

### 20. 2026 T1 Quiz 2 NA, Q10

**Topic:** T5 text-to-text and span corruption · **Routing rationale:** Model objective, transfer, or T5 experiment: Select all correct findings from the T5 paper regarding Unsupervised Pre-training Objectives.

**Source:** [original extracted question](../sources/exam-papers/da5004_2026T1_Q2_NA.md#q10) · Record `da5004_2026T1_Q2_NA--q10`

**Question ID:** `6406532040083`

**Type:** MSQ · **Marks:** 3
**PDF pages:** 5

Select all correct findings from the T5 paper regarding Unsupervised Pre-training Objectives.

**Options**

**A.**

The specific corruption rate (e.g., 10%, 15%, 25%) had a minimal effect on downstream performance.

*Source option ID:* `6406536642460`

**B.**

Using a span length of around 3 tokens performed slightly better than masking single tokens.

*Source option ID:* `6406536642461`

**C.**

The "Deshuffling" objective (reordering shuffled sentences) significantly outperformed the Span Corruption objective.

*Source option ID:* `6406536642462`

**D.**

Replacing a corrupted span with a unique sentinel token worked better than simply dropping the tokens from the input.

*Source option ID:* `6406536642463`

**Source-marked answer (unverified key):**

````text
The specific corruption rate (e.g., 10%, 15%, 25%) had a minimal effect on downstream performance.; Using a span length of around 3 tokens performed slightly better than masking single tokens.; Replacing a corrupted span with a unique sentinel token worked better than simply dropping the tokens from the input.
````

**Source evidence:** [{"page": 5, "bbox": [23.62, 333.3, 119.02, 349.62], "type": "green source option", "detail": "Option A (6406536642460) marked green in portal source."}, {"page": 5, "bbox": [23.62, 370.44, 119.02, 386.76], "type": "green source option", "detail": "Option B (6406536642461) marked green in portal source."}, {"page": 5, "bbox": [23.62, 444.72, 119.02, 461.04], "type": "green source option", "detail": "Option D (6406536642463) marked green in portal source."}]

#### Worked answer

**Answer:** A, B tentatively

**Reasoning:** The T5 study found several corruption rates comparable and used spans of mean length 3; deshuffling was not the winner. Replacement versus dropping had similar performance, so D is not an established universal improvement.

**Status:** `needs_review`.

**Qualification / unresolved evidence:** The comparative wording in B is task-dependent; consult the original table and uncertainty before treating as a categorical result.

---

---
