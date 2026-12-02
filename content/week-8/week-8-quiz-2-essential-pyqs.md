---
title: "Week 8 — Quiz 2 Essential PYQs"
week: 8
status: complete
map: "[[Knowledge-Map]]"
parent: "[[week-8-notes]]"
tags: [llm/week-08, llm/quiz-2, llm/pyq]
---

# Week 8 — Quiz 2 Essential PYQs

**Navigation:** [Quiz 2 study route](../quiz-2-priority-sets.md) · [Full notes](week-8-notes.md) · [Revision sheet](week-8-exam-focused-notes.md) · [Full PYQ bank](week-8-exam-questions.md)

This set contains **22 actual Quiz 2 questions**, selected for coverage of the week’s syllabus and recurring question types. Every entry preserves the original question, any shared passage and source image, plus the bank’s independently derived working. These questions are a study sample, not a promise of exam coverage. Quiz 2 is cumulative from weeks 1 to 8, so revise weeks 1–4 as well. Week 6 has no taught material.

Source-marked responses are extraction evidence; worked answers are derived study aids. Read any qualification beside the answer.

## Coverage and order

| Topic | Selected questions |
| :--- | ---: |
| Web formats and cleaning pipelines | 7 |
| Corpus scale, quality, diversity and mixtures | 2 |
| Deduplication and contamination | 3 |
| Model landscape and design choices | 2 |
| Scaling and compute allocation | 8 |

Work through the numbered questions below without looking at the answers, then check the reasoning. Related multi-part questions retain their original passages.

## Questions and worked answers

<a id="da5004_2024T3_Q2_NA--q149"></a>

### 1. 2024 T3 Quiz 2 NA, Q149

**Topic:** Corpus scale, quality, diversity and mixtures · **Routing rationale:** Design survey, scaling, or training data: Choose all the aspects of the pre-training datasets that impact the model’s performance.

**Source:** [original extracted question](../sources/exam-papers/da5004_2024T3_Q2_NA.md#q149) · Record `da5004_2024T3_Q2_NA--q149`

**Question ID:** `6406531030022`

**Type:** MSQ · **Marks:** 2
**PDF pages:** 7, 8

Choose all the aspects of the pre-training datasets that impact the model’s performance.

**Options**

**A.**

Quality

*Source option ID:* `6406533484143`

*Label added for presentation.*

**B.**

Size

*Source option ID:* `6406533484144`

*Label added for presentation.*

**C.**

Diversity

*Source option ID:* `6406533484145`

*Label added for presentation.*

**D.**

None of these

*Source option ID:* `6406533484146`

*Label added for presentation.*

**Source-marked answer (unverified key):**

````text
Quality / Size / Diversity
````

**Source evidence:** [{"page": 7, "bbox": [23.62, 771.46, 119.02, 804.28], "type": "green source option", "detail": "Options 6406533484143, 6406533484144, and 6406533484145 marked in green font (color 32768)"}]

#### Worked answer

**Answer:** A, B, C

**Reasoning:** Corpus quality, size and diversity each affect the learning distribution and available evidence. None can be discarded as irrelevant.

**Status:** `derived`.

---

---

<a id="da5004_2024T3_Q2_NA--q154"></a>

### 2. 2024 T3 Quiz 2 NA, Q154

**Topic:** Model landscape and design choices · **Routing rationale:** Design survey, scaling, or training data: Which of the following are the design choices for building a large language model?

**Source:** [original extracted question](../sources/exam-papers/da5004_2024T3_Q2_NA.md#q154) · Record `da5004_2024T3_Q2_NA--q154`

**Question ID:** `6406531030025`

**Type:** MSQ · **Marks:** 3
**PDF pages:** 10

Which of the following are the design choices for building a large language model?

**Options**

**A.**

Activation function in feed forward layer

*Source option ID:* `6406533484156`

*Label added for presentation.*

**B.**

Training dataset.

*Source option ID:* `6406533484157`

*Label added for presentation.*

**C.**

Positional encoding

*Source option ID:* `6406533484158`

*Label added for presentation.*

**D.**

Attention mechanism.

*Source option ID:* `6406533484159`

*Label added for presentation.*

**E.**

None of these.

*Source option ID:* `6406533484160`

*Label added for presentation.*

**Source-marked answer (unverified key):**

````text
Activation function in feed forward layer / Training dataset. / Positional encoding / Attention mechanism.
````

**Source evidence:** [{"page": 10, "bbox": [23.62, 290.98, 119.02, 369.76], "type": "green source option", "detail": "Options 6406533484156, 6406533484157, 6406533484158, and 6406533484159 marked in green font (color 32768)"}]

#### Worked answer

**Answer:** A, B, C, D

**Reasoning:** Activation, training data, position information and attention are all design choices in the model-building pipeline.

**Status:** `derived`.

---

---

<a id="da5004_2025T1_Q2_NA--q127"></a>

### 3. 2025 T1 Quiz 2 NA, Q127

**Topic:** Model landscape and design choices · **Routing rationale:** Design survey, scaling, or training data: Which of the following are correct about GPT-3 model with 175B parameters:

**Source:** [original extracted question](../sources/exam-papers/da5004_2025T1_Q2_NA.md#q127) · Record `da5004_2025T1_Q2_NA--q127`

#### Shared passage

**Question ID:** `6406531172695`

**Type:** General Note
**PDF pages:** 1, 2

General Note:

• If you find the given information is insufficient in any of the Numerical Answer Type (NAT) questions, enter -1 as the answer.
• In all your calculations, take at least two digits. For example, if the intermediate result is 1.860875, then take it as 1.86 to the next step.

![Question 118 General Note calculation instructions and NAT insufficiency guidelines](../sources/exam-papers/assets/da5004_2025T1_Q2_NA/q118-ctx-118-stem-01-p002.png)



**Question ID:** `6406531172704`

**Type:** MSQ · **Marks:** 3
**PDF pages:** 6


Which of the following are correct about GPT-3 model with 175B parameters:

**Options**

**A.**

It is an encoder-decoder only model.

*Source option ID:* `6406533952711`

*Label added for presentation.*

**B.**

It uses absolute postional encoding.

*Source option ID:* `6406533952712`

*Label added for presentation.*

**C.**

It uses a composite dataset for pre-training.

*Source option ID:* `6406533952713`

*Label added for presentation.*

**D.**

None of these.

*Source option ID:* `6406533952714`

*Label added for presentation.*

**Source-marked answer (unverified key):**

````text
It uses absolute postional encoding.; It uses a composite dataset for pre-training.
````

**Source evidence:** [{"page": 6, "bbox": [23.62, 223.38, 119.02, 239.7], "type": "green source option", "detail": "Green marked option 6406533952712 (B)"}, {"page": 6, "bbox": [23.62, 244.2, 119.02, 260.52], "type": "green source option", "detail": "Green marked option 6406533952713 (C)"}]

#### Worked answer

**Answer:** B, C

**Reasoning:** GPT-3 is decoder-only, uses learned absolute positional embeddings and is pretrained on a weighted mixture of sources. It is not an encoder-decoder model.

**Status:** `derived`.

---

---

<a id="da5004_2025T2_Q2_NA--q270"></a>

### 4. 2025 T2 Quiz 2 NA, Q270

**Topic:** Scaling and compute allocation · **Routing rationale:** Design survey, scaling, or training data: What is a key implication of scaling laws in large language models?

**Source:** [original extracted question](../sources/exam-papers/da5004_2025T2_Q2_NA.md#q270) · Record `da5004_2025T2_Q2_NA--q270`

**Question ID:** `6406531326572`

**Type:** MCQ · **Marks:** 2
**PDF pages:** 2

What is a key implication of scaling laws in large language models?

**Options**

**A.**

Training longer always leads to better performance

*Source option ID:* `6406534441551`

**B.**

Larger models require less training data

*Source option ID:* `6406534441552`

**C.**

Model size and dataset size must scale together to maintain optimal
performance

*Source option ID:* `6406534441553`

**D.**

None of these

*Source option ID:* `6406534441554`

**Source-marked answer (unverified key):**

````text
Model size and dataset size must scale together to maintain optimal
performance
````

**Source evidence:** [{"page": 2, "bbox": [23.62, 395.08, 131.02, 411.4], "type": "marked-options", "detail": "Green checkmark option 6406534441553"}]

#### Worked answer

**Answer:** C

**Reasoning:** The intended scaling lesson balances parameters and dataset size. Training longer is not always beneficial and larger models do not intrinsically need less data.

**Status:** `derived`.

---

---

<a id="da5004_2024T3_Q2_NA--q153"></a>

### 5. 2024 T3 Quiz 2 NA, Q153

**Topic:** Scaling and compute allocation · **Routing rationale:** Design survey, scaling, or training data: Which of the following is an important implication of the scaling law:

**Source:** [original extracted question](../sources/exam-papers/da5004_2024T3_Q2_NA.md#q153) · Record `da5004_2024T3_Q2_NA--q153`

**Question ID:** `6406531030024`

**Type:** MCQ · **Marks:** 2
**PDF pages:** 9, 10

Which of the following is an important implication of the scaling law:

**Options**

**A.**

Increasing the size of the model only can improve test performance,
irrespective of the size of the training data.

*Source option ID:* `6406533484152`

*Label added for presentation.*

**B.**

Increasing the size of the data only can improve test performance, irrespective
of the size of the model.

*Source option ID:* `6406533484153`

*Label added for presentation.*

**C.**

Both the size of the model and that of the data, have to be increased
appropriately to improve test performance.

*Source option ID:* `6406533484154`

*Label added for presentation.*

**D.**

None of these.

*Source option ID:* `6406533484155`

*Label added for presentation.*

**Source-marked answer (unverified key):**

````text
Both the size of the model and that of the data, have to be increased appropriately to improve test performance.
````

**Source evidence:** [{"page": 10, "bbox": [23.62, 54.64, 119.02, 70.96], "type": "green source option", "detail": "Option 6406533484154 marked in green font (color 32768)"}]

#### Worked answer

**Answer:** C (balanced-scaling principle)

**Reasoning:** Efficient improvement requires allocating model capacity and data together; the 'irrespective' claims in A and B ignore bottlenecks. This does not mean either axis can never improve loss alone.

**Status:** `derived`.

---

---

<a id="da5004_2025T2_Q2_NA--q275"></a>

### 6. 2025 T2 Quiz 2 NA, Q275

**Topic:** Scaling and compute allocation · **Routing rationale:** Design survey, scaling, or training data: Suppose you are given 4x more compute budget to scale a Transformer-based language model. According to scaling laws, what is the best way to utilize this increa

**Source:** [original extracted question](../sources/exam-papers/da5004_2025T2_Q2_NA.md#q275) · Record `da5004_2025T2_Q2_NA--q275`

**Question ID:** `6406531326577`

**Type:** MCQ · **Marks:** 3
**PDF pages:** 4, 5

Suppose you are given 4x more compute budget to scale a Transformer-based language model.
According to scaling laws, what is the best way to utilize this increased compute for optimal
model performance?

**Options**

**A.**

Increase the model size (number of parameters) by 4x and keep the dataset
size and training steps the same.

*Source option ID:* `6406534441571`

**B.**

Train the same model on 4x more data for 4x more steps without changing
the model size.

*Source option ID:* `6406534441572`

**C.**

Increase the model size by approximately 2x and increase the amount of
training data by approximately 2x.

*Source option ID:* `6406534441573`

**D.**

Double the model size and halve the training data size to compensate.

*Source option ID:* `6406534441574`

**Source-marked answer (unverified key):**

````text
Increase the model size by approximately 2x and increase the amount of
training data by approximately 2x.
````

**Source evidence:** [{"page": 4, "bbox": [23.62, 781.21, 131.02, 797.53], "type": "marked-options", "detail": "Green checkmark option 6406534441573"}]

#### Worked answer

**Answer:** C

**Reasoning:** With dense compute proportional to ND, doubling each gives (2N)(2D)=4ND. This is the balanced approximate allocation among the supplied choices; D leaves compute unchanged and A/B allocate to only one axis.

**Status:** `derived`.

---

---

<a id="da5004_2025T2_Q2_NA--q280"></a>

### 7. 2025 T2 Quiz 2 NA, Q280

**Topic:** Scaling and compute allocation · **Routing rationale:** Tests Scaling and compute allocation within the ebook scope for Week 8.

**Source:** [original extracted question](../sources/exam-papers/da5004_2025T2_Q2_NA.md#q280) · Record `da5004_2025T2_Q2_NA--q280`

**Question ID:** `6406531326582`

**Type:** SA · **Marks:** 3
**PDF pages:** 7

Consider the scaling law for pretraining test loss:

$$L(N, D) = \left(\frac{N_c}{N}\right)^{\alpha_N} + \left(\frac{D_c}{D}\right)^{\alpha_D}$$

where $A = \left(\frac{N_c}{N}\right)^{\alpha_N}$, $B = \left(\frac{D_c}{D}\right)^{\alpha_D}$

- $N$: the number of non-embedding parameters
- $D$: the size of the dataset (in tokens)
- $N_c = 8.8 \times 10^8$
- $D_c = 5.4 \times 10^9$
- $\alpha_N = 0.076$
- $\alpha_D = 0.095$

Assume $A = 2B$. What is the approximate ratio of the new loss after doubling $N$ and $D$ to the original loss i.e., $\frac{L(2N, 2D)}{L(N, D)}$? (Answer correct upto 3 digits after the decimal)

![Scaling law for pretraining test loss mathematical formulation and parameter values](../sources/exam-papers/assets/da5004_2025T2_Q2_NA/q280-q280-stem-01-p007.png)


**Source-marked answer (unverified key):**

````text
0.914 to 0.975
````

**Source evidence:** [{"page": 7, "bbox": [22.9, 750.9, 132.2, 788.6], "type": "numeric-answer", "detail": "Possible Answers : 0.914 to 0.975"}]

#### Worked answer

**Answer:** 0.945

**Reasoning:** Use the paper's additive L=A+B, A=2B. Doubling N multiplies A by 2^-0.076; doubling D multiplies B by 2^-0.095. Ratio=(2×2^-0.076+2^-0.095)/3=0.944546959, rounded to 0.945. Verified by codeblocks/02_pyq_calculations.py; constants cancel.

**Status:** `derived`.

---

---

<a id="da5004_2025T3_Q2_NA--q119"></a>

### 8. 2025 T3 Quiz 2 NA, Q119

**Topic:** Scaling and compute allocation · **Routing rationale:** Tests Scaling and compute allocation within the ebook scope for Week 8.

**Source:** [original extracted question](../sources/exam-papers/da5004_2025T3_Q2_NA.md#q119) · Record `da5004_2025T3_Q2_NA--q119`

**Question ID:** `6406531815711`

**Type:** MCQ · **Marks:** 2
**PDF pages:** 9

Consider the scaling law:

$$L(N, D) = \left(\frac{N_c}{N}\right)^{\alpha_N} + \left(\frac{D_c}{D}\right)^{\alpha_D}$$

where $N$ = model parameters, $D$ = training tokens, $N_c, D_c$ = scale constants, $\alpha_N, \alpha_D$ = scaling exponents.

A team trains an LLM and observes the following losses for their model:
1. Training Loss
2. Test Loss (same distribution as training)
3. Test Loss (different distribution from training)

Which loss does $L(N, D)$ represent?

![Question 119 scaling law loss equation L(N, D)](../sources/exam-papers/assets/da5004_2025T3_Q2_NA/q119-q119-stem-01-p009.png)


**Options**

**A.**

Both 2 and 3

*Source option ID:* `6406535903040`

**B.**

Both 1 and 2

*Source option ID:* `6406535903041`

**C.**

1 only

*Source option ID:* `6406535903042`

**D.**

2 only

*Source option ID:* `6406535903043`

**Source-marked answer (unverified key):**

````text
2 only
````

**Source evidence:** [{"page": 9, "bbox": [23.62, 690.67, 131.02, 706.99], "type": "marked-options", "detail": "Green checkmark option 6406535903043"}]

#### Worked answer

**Answer:** D — 2 only

**Reasoning:** The scaling expression predicts held-out test loss on the fitted training distribution. It is not the training loss, and it provides no guarantee for an arbitrary shifted test distribution.

**Status:** `derived`.

---

---

<a id="da5004_2026T2_Q2_NA--q17"></a>

### 9. 2026 T2 Quiz 2 NA, Q17

**Topic:** Scaling and compute allocation · **Routing rationale:** Tests Scaling and compute allocation within the ebook scope for Week 8.

**Source:** [original extracted question](../sources/exam-papers/da5004_2026T2_Q2_NA.md#q17) · Record `da5004_2026T2_Q2_NA--q17`

**Question ID:** `6406532197561`

**Type:** Multiple Choice Question · **Marks:** 3
**PDF pages:** 8

If you have a fixed compute budget ($C$) and choose to train an extraordinarily large model (massive $N$) on a relatively small dataset (small $D$), what is the likely outcome according to scaling laws?

![Question 17 prompt: scaling laws trade-off with fixed compute budget C, massive model size N, and small dataset D](../sources/exam-papers/assets/da5004_2026T2_Q2_NA/q17-q17-stem-01-p008.png)


**Options**

**A.**

The model will be over-trained and memorize the dataset.

*Source option ID:* `6406537135143`

**B.**

The model will be under-trained and less capable than a smaller model trained
on more data with the same compute budget.

*Source option ID:* `6406537135144`

**C.**

The model will perfectly memorize the small dataset and generalize flawlessly.

*Source option ID:* `6406537135145`

**D.**

The model's inference speed will increase dramatically.

*Source option ID:* `6406537135146`

**Source-marked answer (unverified key):**

````text
B
````

**Source evidence:** [{"page": 8, "bbox": [23.6200008392334, 502.9139709472656, 119.01998901367188, 519.2340087890625], "type": "green source option", "detail": "Source option 6406537135144 rendered in green font indicating correct option"}]

#### Worked answer

**Answer:** B

**Reasoning:** At fixed C≈6ND, excessive N leaves too few tokens D. A smaller model exposed to more data can be more compute-efficient; this is undertraining relative to capacity, distinct from many-epoch overfitting.

**Status:** `derived`.

---

---

<a id="da5004_2024T1_Q2_NA--q141"></a>

### 10. 2024 T1 Quiz 2 NA, Q141

**Topic:** Scaling and compute allocation · **Routing rationale:** Design survey, scaling, or training data: Which of the following statements is (are) correct under this setup?

**Source:** [original extracted question](../sources/exam-papers/da5004_2024T1_Q2_NA.md#q141) · Record `da5004_2024T1_Q2_NA--q141`

#### Shared passage

**Question ID:** `640653766134`

**Type:** Comprehension
**PDF pages:** 7, 8

Consider training an encoder-decoder model (say, T5 baseline) on a pre-training dataset that contains 1 Billion tokens. Let the batch size be 64 × 128, that is $2^{13}$ tokens. Suppose the model is trained for $2^{15}$ steps by varying the size of the data (all other aspects are fixed)

A. Train the model only on the first one million tokens, referred to as Model A
B. Train the model on the entire dataset, referred to as Model B

Based on the above data answer the given subquestions.

**Question ID:** `640653766135`

**Type:** MSQ · **Marks:** 4
**PDF pages:** 8


Which of the following statements is (are) correct under this setup?

**Options**

**A.**

Training loss of Model A will be less than training loss of Model B

*Source option ID:* `6406532564138`

**B.**

Training loss of Model B will be less than training loss of Model A

*Source option ID:* `6406532564139`

**C.**

Test loss of Model B will likely be less than test loss of Model A

*Source option ID:* `6406532564140`

**D.**

Test loss of Model A will likely be less than test loss of Model B

*Source option ID:* `6406532564141`

**Source-marked answer (unverified key):**

````text
Training loss of Model A will be less than training loss of Model B, Test loss of Model B will likely be less than test loss of Model A
````

**Source evidence:** [{"page": 8, "bbox": [22.87, 557.0, 118.27, 574.0], "type": "green source option", "detail": "Option 6406532564138 marked with green color 32768"}, {"page": 8, "bbox": [22.87, 629.0, 118.27, 646.0], "type": "green source option", "detail": "Option 6406532564140 marked with green color 32768"}]

#### Worked answer

**Answer:** A, C (expected qualitative comparison)

**Reasoning:** The shared setup processes 2^13 × 2^15 = 268,435,456 tokens. A repeats its 1M-token subset about 268.44 times; B sees about 0.268 of its 1B-token corpus. A is more prone to fitting its small training set; B is expected to generalise better.

**Status:** `needs_review`.

**Qualification / unresolved evidence:** These loss orderings are empirical expectations, not mathematical guarantees without observed learning curves; evaluation training-set conventions also matter.

---

---

<a id="da5004_2024T1_Q2_NA--q142"></a>

### 11. 2024 T1 Quiz 2 NA, Q142

**Topic:** Scaling and compute allocation · **Routing rationale:** Design survey, scaling, or training data: Which of the following modifications will improve the performance of both models?

**Source:** [original extracted question](../sources/exam-papers/da5004_2024T1_Q2_NA.md#q142) · Record `da5004_2024T1_Q2_NA--q142`

#### Shared passage

**Question ID:** `640653766134`

**Type:** Comprehension
**PDF pages:** 7, 8

Consider training an encoder-decoder model (say, T5 baseline) on a pre-training dataset that contains 1 Billion tokens. Let the batch size be 64 × 128, that is $2^{13}$ tokens. Suppose the model is trained for $2^{15}$ steps by varying the size of the data (all other aspects are fixed)

A. Train the model only on the first one million tokens, referred to as Model A
B. Train the model on the entire dataset, referred to as Model B

Based on the above data answer the given subquestions.

**Question ID:** `640653766136`

**Type:** MSQ · **Marks:** 4
**PDF pages:** 8, 9


Which of the following modifications will improve the performance of both models?

**Options**

**A.**

Increasing the training steps helps Model B more than Model A in terms of
generalization performance

*Source option ID:* `6406532564142`

**B.**

Increasing the training steps helps both Model A and Model B in terms of
generalization performance

*Source option ID:* `6406532564143`

**C.**

None of the given modifications helps the model to improve their
generalization performance

*Source option ID:* `6406532564144`

**Source-marked answer (unverified key):**

````text
Increasing the training steps helps Model B more than Model A in terms of generalization performance
````

**Source evidence:** [{"page": 9, "bbox": [22.87, 110.0, 118.27, 146.0], "type": "green source option", "detail": "Option 6406532564142 marked with green color 32768"}]

#### Worked answer

**Answer:** A (expected under the stated small-data comparison)

**Reasoning:** Additional steps expose B to more distinct examples while A has already repeated its small subset hundreds of times. B therefore has more potential benefit before exhausting unique data.

**Status:** `needs_review`.

**Qualification / unresolved evidence:** Exact improvement requires learning curves; B does not follow as a universal claim for both models.

---

---

<a id="da5004_2024T1_Q2_NA--q145"></a>

### 12. 2024 T1 Quiz 2 NA, Q145

**Topic:** Web formats and cleaning pipelines · **Routing rationale:** Design survey, scaling, or training data: Which of the following components in the data pre-processing pipeline removes pages that contain bad words?

**Source:** [original extracted question](../sources/exam-papers/da5004_2024T1_Q2_NA.md#q145) · Record `da5004_2024T1_Q2_NA--q145`

**Question ID:** `640653766140`

**Type:** MCQ · **Marks:** 3
**PDF pages:** 10, 11

Which of the following components in the data pre-processing pipeline removes pages that
contain bad words?

**Options**

**A.**

Language Identification

*Source option ID:* `6406532564159`

**B.**

Exact Deduplication

*Source option ID:* `6406532564160`

**C.**

Fuzzy Deduplication

*Source option ID:* `6406532564161`

**D.**

ML classifiers for quality filtering

*Source option ID:* `6406532564162`

**E.**

Simple heuristics to detect toxic contents

*Source option ID:* `6406532564163`

**Source-marked answer (unverified key):**

````text
Simple heuristics to detect toxic contents
````

**Source evidence:** [{"page": 11, "bbox": [22.87, 355.0, 118.27, 372.0], "type": "green source option", "detail": "Option 6406532564163 marked with green color 32768"}]

#### Worked answer

**Answer:** E

**Reasoning:** A bad-word list or related rule is a toxicity/content heuristic. Language ID, exact/fuzzy deduplication and generic quality scoring have distinct functions.

**Status:** `derived`.

---

---

<a id="da5004_2024T1_Q2_NA--q146"></a>

### 13. 2024 T1 Quiz 2 NA, Q146

**Topic:** Web formats and cleaning pipelines · **Routing rationale:** Design survey, scaling, or training data: Suppose a team wants to build a dataset for a low-resource language. They took all Wikipedia dumps for that language and found that the dataset size was insuffi

**Source:** [original extracted question](../sources/exam-papers/da5004_2024T1_Q2_NA.md#q146) · Record `da5004_2024T1_Q2_NA--q146`

**Question ID:** `640653766141`

**Type:** MCQ · **Marks:** 3
**PDF pages:** 11

Suppose a team wants to build a dataset for a low-resource language. They took all Wikipedia
dumps for that language and found that the dataset size was insufficient. Then the statement that
using years of Common Crawl Snapshots would be helpful to increase the size of the dataset is

**Options**

**A.**

TRUE

*Source option ID:* `6406532564164`

**B.**

FALSE

*Source option ID:* `6406532564165`

**Source-marked answer (unverified key):**

````text
TRUE
````

**Source evidence:** [{"page": 11, "bbox": [22.87, 648.0, 118.27, 665.0], "type": "green source option", "detail": "Option 6406532564164 marked with green color 32768"}]

#### Worked answer

**Answer:** A — TRUE

**Reasoning:** Repeated Common Crawl snapshots can supply additional low-resource-language text beyond Wikipedia, after language identification, cleaning and deduplication. The gain is potential, not guaranteed for every language.

**Status:** `derived`.

---

---

<a id="da5004_2024T1_Q2_NA--q147"></a>

### 14. 2024 T1 Quiz 2 NA, Q147

**Topic:** Deduplication and contamination · **Routing rationale:** Design survey, scaling, or training data: The statement that the presence of significant duplicate contents in the pre-training dataset degrades the performance of Large Language Models is

**Source:** [original extracted question](../sources/exam-papers/da5004_2024T1_Q2_NA.md#q147) · Record `da5004_2024T1_Q2_NA--q147`

**Question ID:** `640653766142`

**Type:** MCQ · **Marks:** 2
**PDF pages:** 11, 12

The statement that the presence of significant duplicate contents in the pre-training dataset
degrades the performance of Large Language Models is

**Options**

**A.**

TRUE

*Source option ID:* `6406532564166`

**B.**

FALSE

*Source option ID:* `6406532564167`

**Source-marked answer (unverified key):**

````text
TRUE
````

**Source evidence:** [{"page": 12, "bbox": [22.87, 260.0, 118.27, 277.0], "type": "green source option", "detail": "Option 6406532564166 marked with green color 32768"}]

#### Worked answer

**Answer:** A — TRUE (reported risk)

**Reasoning:** Substantial repetition changes example weighting and can degrade generalisation or encourage memorisation; the statement describes an empirical risk, not a universal monotonic law.

**Status:** `derived`.

---

---

<a id="da5004_2024T3_Q2_NA--q155"></a>

### 15. 2024 T3 Quiz 2 NA, Q155

**Topic:** Web formats and cleaning pipelines · **Routing rationale:** Design survey, scaling, or training data: Consider an ideal data preprocessing pipeline to prepare a dataset. Which of the following sentences or sets of paragraphs will NOT pass through the pipeline as

**Source:** [original extracted question](../sources/exam-papers/da5004_2024T3_Q2_NA.md#q155) · Record `da5004_2024T3_Q2_NA--q155`

**Question ID:** `6406531030026`

**Type:** MSQ · **Marks:** 3
**PDF pages:** 10

Consider an ideal data preprocessing pipeline to prepare a dataset. Which of the following
sentences or sets of paragraphs will NOT pass through the pipeline as it is?

**Options**

**A.**

“You idiot. All those people from the country Sumatrazia are taking our jobs. If
I get a chance, I will wipe that country off of the face of the planet.”

*Source option ID:* `6406533484161`

*Label added for presentation.*

**B.**

Rajesh is an amazing businessman. He holds a savings account with Dena
bank. His phone number is 9876543210.

*Source option ID:* `6406533484162`

*Label added for presentation.*

**C.**

Deep learning is a subset of Machine Learning.
Deep learning is a subset of Machine Learning.

*Source option ID:* `6406533484163`

*Label added for presentation.*

**D.**

India’s space agency ISRO says it has successfully brought back into Earth’s
orbit a part of the rocket that carried its historic Moon mission recently.

*Source option ID:* `6406533484164`

*Label added for presentation.*

**E.**

Last Saturday, the Board of Control for Cricket in India (BCCI) officially
communicated to the International Cricket Council (ICC) its decision to not send a team for the
2025 ICC Champions Trophy to be held in Pakistan from February 19 to March 9.

*Source option ID:* `6406533484165`

*Label added for presentation.*

**F.**

None of these.

*Source option ID:* `6406533484166`

*Label added for presentation.*

**Source-marked answer (unverified key):**

````text
“You idiot. All those people from the country Sumatrazia are taking our jobs. If I get a chance, I will wipe that country off of the face of the planet.” / Rajesh is an amazing businessman. He holds a savings account with Dena bank. His phone number is 9876543210. / Deep learning is a subset of Machine Learning.
Deep learning is a subset of Machine Learning.
````

**Source evidence:** [{"page": 10, "bbox": [23.62, 531.82, 119.02, 622.42], "type": "green source option", "detail": "Options 6406533484161, 6406533484162, and 6406533484163 marked in green font (color 32768)"}]

#### Worked answer

**Answer:** A, B, C

**Reasoning:** A contains targeted hateful content; B includes personal identifiers; C repeats a passage. A policy pipeline may reject/redact/deduplicate these, so they do not pass unchanged. D and E have no stated reason for rejection under these rules.

**Status:** `derived`.

---

---

<a id="da5004_2025T3_Q2_NA--q114"></a>

### 16. 2025 T3 Quiz 2 NA, Q114

**Topic:** Corpus scale, quality, diversity and mixtures · **Routing rationale:** Design survey, scaling, or training data: Which of the following is/are primarily multilingual datasets? Select all that apply.

**Source:** [original extracted question](../sources/exam-papers/da5004_2025T3_Q2_NA.md#q114) · Record `da5004_2025T3_Q2_NA--q114`

**Question ID:** `6406531815706`

**Type:** MSQ · **Marks:** 3
**PDF pages:** 6

Which of the following is/are primarily multilingual datasets? Select all that apply.

**Options**

**A.**

Sangraha

*Source option ID:* `6406535903018`

**B.**

DOLMA

*Source option ID:* `6406535903019`

**C.**

BookCorpus

*Source option ID:* `6406535903020`

**D.**

CommonCrawl

*Source option ID:* `6406535903021`

**Source-marked answer (unverified key):**

````text
Sangraha; CommonCrawl
````

**Source evidence:** [{"page": 6, "bbox": [23.62, 484.85, 131.02, 501.17], "type": "marked-options", "detail": "Green checkmark option 6406535903018"}, {"page": 6, "bbox": [23.62, 608.69, 131.02, 625.01], "type": "marked-options", "detail": "Green checkmark option 6406535903021"}]

#### Worked answer

**Answer:** A, D

**Reasoning:** Sangraha is multilingual and Common Crawl contains many languages. Dolma and BookCorpus are primarily English collections in this comparison.

**Status:** `derived`.

---

---

<a id="da5004_2025T3_Q2_NA--q116"></a>

### 17. 2025 T3 Quiz 2 NA, Q116

**Topic:** Web formats and cleaning pipelines · **Routing rationale:** Design survey, scaling, or training data: A data preprocessing pipeline removed data from the Common Crawl snapshot in three stages: 50% after language identification, 24% of the remaining after quality

**Source:** [original extracted question](../sources/exam-papers/da5004_2025T3_Q2_NA.md#q116) · Record `da5004_2025T3_Q2_NA--q116`

**Question ID:** `6406531815708`

**Type:** MCQ · **Marks:** 2
**PDF pages:** 7

A data preprocessing pipeline removed data from the Common Crawl snapshot in three stages: 50% after language identification, 24% of the remaining after quality filtering, and 12% of what remained after deduplication. What percentage of the original Common Crawl snapshot remains in the final dataset? (Choose the closest number)

**Options**

**A.**

21%

*Source option ID:* `6406535903028`

**B.**

66%

*Source option ID:* `6406535903029`

**C.**

33%

*Source option ID:* `6406535903030`

**D.**

50%

*Source option ID:* `6406535903031`

**Source-marked answer (unverified key):**

````text
33%
````

**Source evidence:** [{"page": 7, "bbox": [23.62, 497.02, 131.02, 513.34], "type": "marked-options", "detail": "Green checkmark option 6406535903030"}]

#### Worked answer

**Answer:** C — 33% (33.44% before rounding)

**Reasoning:** Remaining fraction is 0.50×0.76×0.88=0.3344. Each percentage removal applies to the remainder, not the original total. Verified by codeblocks/02_pyq_calculations.py.

**Status:** `derived`.

---

---

<a id="da5004_2025T3_Q2_NA--q117"></a>

### 18. 2025 T3 Quiz 2 NA, Q117

**Topic:** Web formats and cleaning pipelines · **Routing rationale:** Design survey, scaling, or training data: A data preprocessing pipeline needs to apply the following steps on raw Common Crawl data: 1. Fuzzy deduplication (using MinHash) 2. Toxicity detection (using M

**Source:** [original extracted question](../sources/exam-papers/da5004_2025T3_Q2_NA.md#q117) · Record `da5004_2025T3_Q2_NA--q117`

**Question ID:** `6406531815709`

**Type:** MCQ · **Marks:** 3
**PDF pages:** 7, 8

A data preprocessing pipeline needs to apply the following steps on raw Common Crawl data:

1. Fuzzy deduplication (using MinHash)
2. Toxicity detection (using ML-based classifiers)
3. PII removal (using regex patterns)

4. Exact deduplication (using hash-based matching)
5. Quality filtering (using several rule-based heuristics)
6. URL Filtering

What is the most efficient sequence to apply these steps?

**Options**

**A.**

6 → 4 → 1 → 5 → 2 → 3

*Source option ID:* `6406535903032`

**B.**

1 → 4 → 2 → 5 → 3 → 6

*Source option ID:* `6406535903033`

**C.**

5 → 6 → 4 → 1 → 2 → 3

*Source option ID:* `6406535903034`

**D.**

4 → 5 → 6 → 1 → 3 → 2

*Source option ID:* `6406535903035`

**Source-marked answer (unverified key):**

````text
6 → 4 → 1 → 5 → 2 → 3
````

**Source evidence:** [{"page": 8, "bbox": [23.62, 187.8, 131.02, 205.8], "type": "marked-options", "detail": "Green checkmark option 6406535903032"}]

#### Worked answer

**Answer:** A is a plausible course recipe; no universal optimum is determined.

**Reasoning:** A begins with cheap URL filtering, then exact matching before approximate matching, and places learned toxicity classification later. Efficiency depends on stage cost, selectivity, data dependencies and the matching unit; another ordering may cost less.

**Status:** `needs_review`.

**Qualification / unresolved evidence:** No costs or selectivities are specified, so 'most efficient' cannot be proven from the prompt alone. Keep the source-marked answer separate from this qualification.

---

---

<a id="da5004_2026T1_Q2_NA--q21"></a>

### 19. 2026 T1 Quiz 2 NA, Q21

**Topic:** Web formats and cleaning pipelines · **Routing rationale:** Design survey, scaling, or training data: To obtain high-quality training text from raw web data for large language models, which of the following mechanisms are typically included in the pre-processing

**Source:** [original extracted question](../sources/exam-papers/da5004_2026T1_Q2_NA.md#q21) · Record `da5004_2026T1_Q2_NA--q21`

**Question ID:** `6406532040086`

**Type:** MSQ · **Marks:** 2
**PDF pages:** 11

To obtain high-quality training text from raw web data for large language models, which of the following mechanisms are typically included in the pre-processing pipeline?

**Options**

**A.**

Tokenizing text into subword units using Byte Pair Encoding (BPE)

*Source option ID:* `6406536642472`

**B.**

Deduplicating content at line, paragraph, and document levels

*Source option ID:* `6406536642473`

**C.**

Detecting and filtering toxic content such as hate speech and profanity

*Source option ID:* `6406536642474`

**D.**

Identifying the language of web pages

*Source option ID:* `6406536642475`

**E.**

Assessing the quality of content to remove low-value or spam text

*Source option ID:* `6406536642476`

**F.**

Detecting and removing Personally Identifiable Information (PII)

*Source option ID:* `6406536642477`

**G.**

Fine-tuning the model using reinforcement learning from human feedback (RLHF)

*Source option ID:* `6406536642478`

**Source-marked answer (unverified key):**

````text
Deduplicating content at line, paragraph, and document levels; Detecting and filtering toxic content such as hate speech and profanity; Identifying the language of web pages; Assessing the quality of content to remove low-value or spam text; Detecting and removing Personally Identifiable Information (PII)
````

**Source evidence:** [{"page": 11, "bbox": [23.62, 448.54, 119.02, 464.86], "type": "green source option", "detail": "Option B (6406536642473) marked green in portal source."}, {"page": 11, "bbox": [23.62, 469.36, 119.02, 485.68], "type": "green source option", "detail": "Option C (6406536642474) marked green in portal source."}, {"page": 11, "bbox": [23.62, 490.18, 119.02, 506.5], "type": "green source option", "detail": "Option D (6406536642475) marked green in portal source."}, {"page": 11, "bbox": [23.62, 511.0, 119.02, 527.32], "type": "green source option", "detail": "Option E (6406536642476) marked green in portal source."}, {"page": 11, "bbox": [23.62, 531.82, 119.02, 548.14], "type": "green source option", "detail": "Option F (6406536642477) marked green in portal source."}]

#### Worked answer

**Answer:** B, C, D, E, F; A depends on the pipeline boundary.

**Reasoning:** Deduplication, toxicity filtering, language ID, quality assessment and PII handling clean web text. BPE converts text into model tokens after or alongside cleaning; RLHF is post-training rather than corpus preprocessing.

**Status:** `needs_review`.

**Qualification / unresolved evidence:** If 'pre-processing pipeline' includes final tokenisation, A is also valid. If restricted to mechanisms obtaining high-quality text, B–F is the intended set. BPE itself does not assess text quality.

---

---

<a id="da5004_2026T1_Q2_NA--q22"></a>

### 20. 2026 T1 Quiz 2 NA, Q22

**Topic:** Deduplication and contamination · **Routing rationale:** Design survey, scaling, or training data: Which of the following statements correctly explain the importance of deduplication during preprocessing of large-scale datasets used for training Deep Learning

**Source:** [original extracted question](../sources/exam-papers/da5004_2026T1_Q2_NA.md#q22) · Record `da5004_2026T1_Q2_NA--q22`

**Question ID:** `6406532040087`

**Type:** MSQ · **Marks:** 2
**PDF pages:** 11, 12

Which of the following statements correctly explain the importance of deduplication during preprocessing of large-scale datasets used for training Deep Learning or Large Language Models?

**Options**

**A.**

Deduplication reduces the risk of overfitting by preventing repeated samples from dominating the gradient updates.

*Source option ID:* `6406536642479`

**B.**

Deduplication guarantees that the trained model will achieve higher accuracy on all downstream tasks.

*Source option ID:* `6406536642480`

**C.**

Deduplication helps avoid data leakage between training and evaluation sets,

leading to more reliable performance metrics.

*Source option ID:* `6406536642481`

**D.**

Deduplication eliminates the need for regularization techniques such as dropout and weight decay.

*Source option ID:* `6406536642482`

**Source-marked answer (unverified key):**

````text
Deduplication reduces the risk of overfitting by preventing repeated samples from dominating the gradient updates.; Deduplication helps avoid data leakage between training and evaluation sets, leading to more reliable performance metrics.
````

**Source evidence:** [{"page": 11, "bbox": [23.62, 726.52, 119.02, 742.84], "type": "green source option", "detail": "Option A (6406536642479) marked green in portal source."}, {"page": 11, "bbox": [23.62, 800.8, 119.02, 817.12], "type": "green source option", "detail": "Option C (6406536642481) marked green in portal source."}]

#### Worked answer

**Answer:** A, C

**Reasoning:** Deduplication prevents repeated examples from dominating and helps reduce cross-split leakage when applied appropriately. It neither guarantees every task improves nor replaces dropout/weight decay.

**Status:** `derived`.

---

---

<a id="da5004_2026T2_Q2_NA--q14"></a>

### 21. 2026 T2 Quiz 2 NA, Q14

**Topic:** Web formats and cleaning pipelines · **Routing rationale:** Design survey, scaling, or training data: When comparing the C4 dataset to an 'Unfiltered-C4' dataset that is 8 times larger, what was the observed effect on downstream task performance?

**Source:** [original extracted question](../sources/exam-papers/da5004_2026T2_Q2_NA.md#q14) · Record `da5004_2026T2_Q2_NA--q14`

**Question ID:** `6406532197558`

**Type:** Multiple Choice Question · **Marks:** 3
**PDF pages:** 7

When comparing the C4 dataset to an 'Unfiltered-C4' dataset that is 8 times larger, what was the observed effect on downstream task performance?

**Options**

**A.**

Performance remained identical, suggesting a saturation point in data utility.

*Source option ID:* `6406537135131`

**B.**

Performance improved only for high-resource tasks like translation.

*Source option ID:* `6406537135132`

**C.**

Performance improved significantly due to the increased diversity of data.

*Source option ID:* `6406537135133`

**D.**

Performance degraded across all tasks despite the larger scale.

*Source option ID:* `6406537135134`

**Source-marked answer (unverified key):**

````text
D
````

**Source evidence:** [{"page": 7, "bbox": [23.6200008392334, 613.4240112304688, 119.01998901367188, 629.7440185546875], "type": "green source option", "detail": "Source option 6406537135134 rendered in green font indicating correct option"}]

#### Worked answer

**Answer:** D is the intended qualitative answer; 'all tasks' needs qualification.

**Reasoning:** T5's unfiltered-C4 comparison demonstrates that greater volume does not ensure better transfer and filtering can improve results. The option captures that direction; task-by-task results and variation must be consulted for a literal all-task claim.

**Status:** `needs_review`.

**Qualification / unresolved evidence:** The paper's aggregate experiment does not justify a universal guarantee that filtering improves every task; no new benchmark was run here.

---

---

<a id="da5004_2026T2_Q2_NA--q16"></a>

### 22. 2026 T2 Quiz 2 NA, Q16

**Topic:** Deduplication and contamination · **Routing rationale:** Design survey, scaling, or training data: Which of the following is a reported negative effect of including significantly duplicated content in LLM training data?

**Source:** [original extracted question](../sources/exam-papers/da5004_2026T2_Q2_NA.md#q16) · Record `da5004_2026T2_Q2_NA--q16`

**Question ID:** `6406532197560`

**Type:** Multiple Choice Question · **Marks:** 3
**PDF pages:** 8

Which of the following is a reported negative effect of including significantly duplicated content in LLM training data?

**Options**

**A.**

It decreases the model's overall inference speed during deployment.

*Source option ID:* `6406537135139`

**B.**

It causes the model to generate repeated sequences much more frequently.

*Source option ID:* `6406537135140`

**C.**

It permanently reduces the maximum supported context window length.

*Source option ID:* `6406537135141`

**D.**

It causes the model to lose the ability to process multilingual input.

*Source option ID:* `6406537135142`

**Source-marked answer (unverified key):**

````text
B
````

**Source evidence:** [{"page": 8, "bbox": [23.6200008392334, 244.2040252685547, 119.01998901367188, 260.5240173339844], "type": "green source option", "detail": "Source option 6406537135140 rendered in green font indicating correct option"}]

#### Worked answer

**Answer:** B

**Reasoning:** Duplicate passages increase the risk of verbatim or repeated generation. They do not directly change the architecture's context limit or guarantee any inference-speed change.

**Status:** `derived`.

---

---
