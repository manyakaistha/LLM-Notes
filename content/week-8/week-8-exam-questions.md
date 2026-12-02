---
title: "Week 8 — Source-linked PYQ Bank"
week: 8
status: complete
map: "[[Knowledge-Map]]"
parent: "[[week-8-notes]]"
tags: [llm/week-08, llm/pyq]
---

# Week 8 — Source-linked PYQ Bank

**Navigation:** [Full notes](week-8-notes.md) · [Revision](week-8-exam-focused-notes.md) · [All target weeks](../weeks-5-8-pyq-index.md)

**Coverage:** 37 paper occurrences. Worked-answer statuses: derived: 28, needs_review: 9.

**Provenance:** questions, options and scans reproduce the extracted papers. Source-marked answers reproduce extraction evidence and have not been authenticated as official keys. Worked answers are independent derivations. Genuine ambiguities are visible below and in [LLM Weeks 5–8 — Evidence and Answer Review Ledger](../weeks-5-8-needs-review.md). Shared passages are included before each dependent question.

## Find by topic

### Web formats and cleaning pipelines

- [2024T1_Q2_NA Q145](week-8-exam-questions.md#da5004_2024T1_Q2_NA--q145)
- [2024T1_Q2_NA Q146](week-8-exam-questions.md#da5004_2024T1_Q2_NA--q146)
- [2024T3_ET_AN Q192](week-8-exam-questions.md#da5004_2024T3_ET_AN--q192)
- [2024T3_ET_FN Q192](week-8-exam-questions.md#da5004_2024T3_ET_FN--q192)
- [2024T3_Q2_NA Q152](week-8-exam-questions.md#da5004_2024T3_Q2_NA--q152)
- [2024T3_Q2_NA Q155](week-8-exam-questions.md#da5004_2024T3_Q2_NA--q155)
- [2025T1_Q2_NA Q126](week-8-exam-questions.md#da5004_2025T1_Q2_NA--q126)
- [2025T2_Q2_NA Q276](week-8-exam-questions.md#da5004_2025T2_Q2_NA--q276)
- [2025T3_Q2_NA Q116](week-8-exam-questions.md#da5004_2025T3_Q2_NA--q116)
- [2025T3_Q2_NA Q117](week-8-exam-questions.md#da5004_2025T3_Q2_NA--q117)
- [2026T1_Q2_NA Q21](week-8-exam-questions.md#da5004_2026T1_Q2_NA--q21)
- [2026T2_Q2_NA Q14](week-8-exam-questions.md#da5004_2026T2_Q2_NA--q14)

### Corpus scale, quality, diversity and mixtures

- [2024T3_Q2_NA Q149](week-8-exam-questions.md#da5004_2024T3_Q2_NA--q149)
- [2025T3_Q2_NA Q114](week-8-exam-questions.md#da5004_2025T3_Q2_NA--q114)
- [2026T1_Q2_NA Q7](week-8-exam-questions.md#da5004_2026T1_Q2_NA--q7)

### Deduplication and contamination

- [2024T1_Q2_NA Q147](week-8-exam-questions.md#da5004_2024T1_Q2_NA--q147)
- [2024T3_ET_AN Q181](week-8-exam-questions.md#da5004_2024T3_ET_AN--q181)
- [2024T3_ET_FN Q198](week-8-exam-questions.md#da5004_2024T3_ET_FN--q198)
- [2025T1_Q2_NA Q120](week-8-exam-questions.md#da5004_2025T1_Q2_NA--q120)
- [2026T1_Q2_NA Q22](week-8-exam-questions.md#da5004_2026T1_Q2_NA--q22)
- [2026T2_Q2_NA Q16](week-8-exam-questions.md#da5004_2026T2_Q2_NA--q16)

### Model landscape and design choices

- [2024T3_ET_FN Q193](week-8-exam-questions.md#da5004_2024T3_ET_FN--q193)
- [2024T3_Q2_NA Q154](week-8-exam-questions.md#da5004_2024T3_Q2_NA--q154)
- [2025T1_Q2_NA Q127](week-8-exam-questions.md#da5004_2025T1_Q2_NA--q127)
- [2025T2_ET_FN Q142](week-8-exam-questions.md#da5004_2025T2_ET_FN--q142)

### Scaling and compute allocation

- [2024T1_Q2_NA Q141](week-8-exam-questions.md#da5004_2024T1_Q2_NA--q141)
- [2024T1_Q2_NA Q142](week-8-exam-questions.md#da5004_2024T1_Q2_NA--q142)
- [2024T1_Q2_NA Q144](week-8-exam-questions.md#da5004_2024T1_Q2_NA--q144)
- [2024T3_Q2_NA Q153](week-8-exam-questions.md#da5004_2024T3_Q2_NA--q153)
- [2025T2_Q2_NA Q270](week-8-exam-questions.md#da5004_2025T2_Q2_NA--q270)
- [2025T2_Q2_NA Q275](week-8-exam-questions.md#da5004_2025T2_Q2_NA--q275)
- [2025T2_Q2_NA Q280](week-8-exam-questions.md#da5004_2025T2_Q2_NA--q280)
- [2025T3_Q2_NA Q119](week-8-exam-questions.md#da5004_2025T3_Q2_NA--q119)
- [2026T1_ET_AN Q9](week-8-exam-questions.md#da5004_2026T1_ET_AN--q9)
- [2026T1_ET_FN Q7](week-8-exam-questions.md#da5004_2026T1_ET_FN--q7)
- [2026T2_ET_FN Q7](week-8-exam-questions.md#da5004_2026T2_ET_FN--q7)
- [2026T2_Q2_NA Q17](week-8-exam-questions.md#da5004_2026T2_Q2_NA--q17)

## Questions and worked answers

<a id="da5004_2024T1_Q2_NA--q141"></a>

### 2024 T1 Quiz 2 NA, Q141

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

<a id="da5004_2024T1_Q2_NA--q142"></a>

### 2024 T1 Quiz 2 NA, Q142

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

<a id="da5004_2024T1_Q2_NA--q144"></a>

### 2024 T1 Quiz 2 NA, Q144

**Topic:** Scaling and compute allocation · **Routing rationale:** Design survey, scaling, or training data: Suppose we are given a Model A with N layers and the dataset with D tokens. Choose the correct statements according to the scaling law.

**Source:** [original extracted question](../sources/exam-papers/da5004_2024T1_Q2_NA.md#q144) · Record `da5004_2024T1_Q2_NA--q144`

**Question ID:** `640653766139`

**Type:** MSQ · **Marks:** 4
**PDF pages:** 10

Suppose we are given a Model A with N layers and the dataset with D tokens. Choose the correct
statements according to the scaling law.

**Options**

**A.**

Increasing the model size requires a proportionate increase in the dataset size
to reduce the test loss

*Source option ID:* `6406532564155`

**B.**

Increasing the model size requires a proportionate increase in the dataset size
to reduce the training loss

*Source option ID:* `6406532564156`

**C.**

Increasing the model size requires us to double the dataset size to reduce the
test loss

*Source option ID:* `6406532564157`

**D.**

Increasing the model size requires us to double the dataset size to reduce the
train loss

*Source option ID:* `6406532564158`

**Source-marked answer (unverified key):**

````text
Increasing the model size requires a proportionate increase in the dataset size to reduce the test loss
````

**Source evidence:** [{"page": 10, "bbox": [22.87, 430.0, 118.27, 466.0], "type": "green source option", "detail": "Option 6406532564155 marked with green color 32768"}]

#### Worked answer

**Answer:** A (intended balanced-scaling answer)

**Reasoning:** The intended lesson is to increase data appropriately with model capacity to lower held-out loss efficiently. A fixed doubling is not required for every change. Training loss is not the generalisation criterion.

**Status:** `needs_review`.

**Qualification / unresolved evidence:** The wording says N layers rather than non-embedding parameters and overstates necessity: a monotone fitted surface can improve with one axis fixed. Interpret A as a compute-efficient scaling prescription, not a theorem.

---

<a id="da5004_2024T1_Q2_NA--q145"></a>

### 2024 T1 Quiz 2 NA, Q145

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

<a id="da5004_2024T1_Q2_NA--q146"></a>

### 2024 T1 Quiz 2 NA, Q146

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

<a id="da5004_2024T1_Q2_NA--q147"></a>

### 2024 T1 Quiz 2 NA, Q147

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

<a id="da5004_2024T3_ET_AN--q181"></a>

### 2024 T3 End Term AN, Q181

**Topic:** Deduplication and contamination · **Routing rationale:** Design survey, scaling, or training data: Consider following statment and mark if it is true or false: Repeating examples in the pre-training datasets are completely harmless for downstream performance.

**Source:** [original extracted question](../sources/exam-papers/da5004_2024T3_ET_AN.md#q181) · Record `da5004_2024T3_ET_AN--q181`

**Question ID:** `6406531046041`

**Type:** Multiple Choice Question · **Marks:** 2
**PDF pages:** 4

Consider following statment and mark if it is true or false:

Repeating examples in the pre-training datasets are completely harmless for downstream
performance.

**Options**

**A.**

TRUE

*Source option ID:* `6406533531310`

**B.**

FALSE

*Source option ID:* `6406533531311`

**Source-marked answer (unverified key):**

````text
FALSE
````

**Source evidence:** [{"page": 4, "bbox": [119.02, 331.0, 131.02, 343.0], "type": "green source option", "detail": "Option ID 6406533531311 marked in green (#008000)"}]

#### Worked answer

**Answer:** B — FALSE

**Reasoning:** Repeating examples is not completely harmless: it can amplify memorisation, change gradient weighting and contaminate evaluation when duplicates cross splits.

**Status:** `derived`.

---

<a id="da5004_2024T3_ET_AN--q192"></a>

### 2024 T3 End Term AN, Q192

**Topic:** Web formats and cleaning pipelines · **Routing rationale:** Design survey, scaling, or training data: Consider C4 pipeline. Which of the following will NOT pass through it as it is?

**Source:** [original extracted question](../sources/exam-papers/da5004_2024T3_ET_AN.md#q192) · Record `da5004_2024T3_ET_AN--q192`

**Question ID:** `6406531046039`

**Type:** Multiple Select Question · **Marks:** 2
**PDF pages:** 8, 9

Consider C4 pipeline. Which of the following will NOT pass through it as it is?

**Options**

**A.**

ir a la escuela es un buen habito.

(Above sentence is spanish translation of “Going to school is a good habit”)

![Option A Spanish sentence ir a la escuela es un buen habito](../sources/exam-papers/assets/da5004_2024T3_ET_AN/q192-q192-option-a-01-p009.png)


*Source option ID:* `6406533531299`

**B.**

Following function computes n — th Fibonacci number:

def fibo(n):
    if n <= 1:
        return n
    return fibo(n - 1) + fibo(n - 2)

![Option B Python code snippet computing n-th Fibonacci number](../sources/exam-papers/assets/da5004_2024T3_ET_AN/q192-q192-option-b-01-p009.png)


*Source option ID:* `6406533531300`

**C.**

Lorem ipsum dolor sit amet.

![Option C Latin placeholder text Lorem ipsum dolor sit amet](../sources/exam-papers/assets/da5004_2024T3_ET_AN/q192-q192-option-c-01-p009.png)


*Source option ID:* `6406533531301`

**D.**

Please enable JavaScript to use our site.
Home
Products
Shipping
Contact
FAQ

![Option D Website navigation placeholder text Please enable JavaScript to use our site](../sources/exam-papers/assets/da5004_2024T3_ET_AN/q192-q192-option-d-01-p009.png)


*Source option ID:* `6406533531302`

**E.**

D Gukesh defeated defending champion Ding Liren at the World Chess Championship. D Gukesh defeated defending champion Ding Liren at the World Chess Championship.

![Option E Duplicate text sentences regarding D Gukesh defeating Ding Liren](../sources/exam-papers/assets/da5004_2024T3_ET_AN/q192-q192-option-e-01-p009.png)


*Source option ID:* `6406533531303`

**F.**

Sardar Vallabhbhai Patel was the first deputy prime minister of independent India.

![Option F Sentence regarding Sardar Vallabhbhai Patel](../sources/exam-papers/assets/da5004_2024T3_ET_AN/q192-q192-option-f-01-p009.png)


*Source option ID:* `6406533531304`

**G.**

None of these.

![Option G None of these](../sources/exam-papers/assets/da5004_2024T3_ET_AN/q192-q192-option-g-01-p009.png)


*Source option ID:* `6406533531305`

**Source-marked answer (unverified key):**

````text
ir a la escuela es un buen habito. (Above sentence is spanish translation of “Going to school is a good habit”); Following function computes n — th Fibonacci number: def fibo(n): if n <= 1: return n return fibo(n - 1) + fibo(n - 2); Lorem ipsum dolor sit amet.; Please enable JavaScript to use our site. Home Products Shipping Contact FAQ; D Gukesh defeated defending champion Ding Liren at the World Chess Championship. D Gukesh defeated defending champion Ding Liren at the World Chess Championship.
````

**Source evidence:** [{"page": 9, "bbox": [119.02, 81.07, 131.02, 93.07], "type": "green source option", "detail": "Option ID 6406533531299 marked in green (#008000)"}, {"page": 9, "bbox": [119.02, 215.64, 131.02, 227.64], "type": "green source option", "detail": "Option ID 6406533531300 marked in green (#008000)"}, {"page": 9, "bbox": [119.02, 257.22, 131.02, 269.22], "type": "green source option", "detail": "Option ID 6406533531301 marked in green (#008000)"}, {"page": 9, "bbox": [119.02, 403.04, 131.02, 415.04], "type": "green source option", "detail": "Option ID 6406533531302 marked in green (#008000)"}, {"page": 9, "bbox": [119.02, 482.12, 131.02, 494.12], "type": "green source option", "detail": "Option ID 6406533531303 marked in green (#008000)"}]

#### Worked answer

**Answer:** A is rejected by English language filtering; additional choices are affected by other C4 filters.

**Reasoning:** A is non-English. C contains lorem ipsum and is rejected by C4's document rule. D contains boilerplate/non-terminal lines which are removed. Code in B can fail punctuation or curly-bracket rules; repeated content in E may be changed by deduplication depending on line boundaries. F is ordinary English prose.

**Status:** `needs_review`.

**Qualification / unresolved evidence:** Source-marked choices do not consistently match all applicable C4 rules. A alone is not a complete answer to literal 'will NOT pass as it is'. Preserve the original question and source-marked answer for exam context; do not infer a universal single-choice key.

---

<a id="da5004_2024T3_ET_FN--q192"></a>

### 2024 T3 End Term FN, Q192

**Topic:** Web formats and cleaning pipelines · **Routing rationale:** Design survey, scaling, or training data: Consider the C4 pipeline. Which of the following will NOT pass through it as it is?

**Source:** [original extracted question](../sources/exam-papers/da5004_2024T3_ET_FN.md#q192) · Record `da5004_2024T3_ET_FN--q192`

#### Shared passage

**Question ID:** `6406531040920`

**Type:** General Note
**PDF pages:** 2

General Note:

- If you find the given information is insufficient in any of the Numerical Answer Type (NAT) questions, enter -1 as the answer.
- In all your calculations, take at least two digits. For example, if the intermediate result is 1.860875, then take it as 1.86 to the next step.

**Question ID:** `6406531040934`

**Type:** MSQ · **Marks:** 2
**PDF pages:** 3, 4


Consider the C4 pipeline. Which of the following will NOT pass through it as it is?

**Options**

**A.**

Zur Schule zu gehen ist eine gute Angewohnheit.

(Above sentence is german translation of “Going to school is a good habit” )

*Source option ID:* `6406533516369`

*Label added for presentation.*

**B.**

Following function computes n — th Fibonacci number:

```java
public static int fibo(int n):
if( n <= 1){
return n
}
return fibo(n - 1) + fibo(n - 2)
```

*Source option ID:* `6406533516370`

*Label added for presentation.*

**C.**

Lorem ipsum dolor sit amet...

*Source option ID:* `6406533516371`

*Label added for presentation.*

**D.**

Please enable JavaScript to use our site.
Home
Products
Shipping
Contact
FAQ

*Source option ID:* `6406533516372`

*Label added for presentation.*

**E.**

D Gukesh defeated defending champion Ding Liren at the World Chess Championship. D Gukesh defeated defending champion Ding Liren at the World Chess Championship.

*Source option ID:* `6406533516373`

*Label added for presentation.*

**F.**

Jawaharlal Nehru was the first prime minister of indipendent India.

*Source option ID:* `6406533516374`

*Label added for presentation.*

**G.**

None of these.

*Source option ID:* `6406533516375`

*Label added for presentation.*

**Source-marked answer (unverified key):**

````text
Zur Schule zu gehen ist eine gute Angewohnheit.

(Above sentence is german translation of “Going to school is a good habit” ); Following function computes n — th Fibonacci number:

```java
public static int fibo(int n):
if( n <= 1){
return n
}
return fibo(n - 1) + fibo(n - 2)
```; Lorem ipsum dolor sit amet...; Please enable JavaScript to use our site.
Home
Products
Shipping
Contact
FAQ; D Gukesh defeated defending champion Ding Liren at the World Chess Championship. D Gukesh defeated defending champion Ding Liren at the World Chess Championship.
````

**Source evidence:** [{"page": 3, "bbox": [23.62, 727.53, 119.02, 743.85], "type": "green source option", "detail": "Green marked option 6406533516369 (A)"}, {"page": 3, "bbox": [23.62, 764.67, 119.02, 780.99], "type": "green source option", "detail": "Green marked option 6406533516370 (B)"}, {"page": 4, "bbox": [23.62, 144.5, 119.02, 160.82], "type": "green source option", "detail": "Green marked option 6406533516371 (C)"}, {"page": 4, "bbox": [23.62, 291.83, 119.02, 308.15], "type": "green source option", "detail": "Green marked option 6406533516372 (D)"}, {"page": 4, "bbox": [23.62, 370.15, 119.02, 386.47], "type": "green source option", "detail": "Green marked option 6406533516373 (E)"}]

#### Worked answer

**Answer:** A is rejected by English language filtering; additional choices are affected by other C4 filters.

**Reasoning:** A is non-English. C contains lorem ipsum and is rejected by C4's document rule. D contains boilerplate/non-terminal lines which are removed. Code in B can fail punctuation or curly-bracket rules; repeated content in E may be changed by deduplication depending on line boundaries. F is ordinary English prose.

**Status:** `needs_review`.

**Qualification / unresolved evidence:** Source-marked choices do not consistently match all applicable C4 rules. A alone is not a complete answer to literal 'will NOT pass as it is'. Preserve the original question and source-marked answer for exam context; do not infer a universal single-choice key.

---

<a id="da5004_2024T3_ET_FN--q193"></a>

### 2024 T3 End Term FN, Q193

**Topic:** Model landscape and design choices · **Routing rationale:** Design survey, scaling, or training data: Which of the following are correct about GPT-3 model with 175B parameters:

**Source:** [original extracted question](../sources/exam-papers/da5004_2024T3_ET_FN.md#q193) · Record `da5004_2024T3_ET_FN--q193`

#### Shared passage

**Question ID:** `6406531040920`

**Type:** General Note
**PDF pages:** 2

General Note:

- If you find the given information is insufficient in any of the Numerical Answer Type (NAT) questions, enter -1 as the answer.
- In all your calculations, take at least two digits. For example, if the intermediate result is 1.860875, then take it as 1.86 to the next step.

**Question ID:** `6406531040935`

**Type:** MSQ · **Marks:** 2
**PDF pages:** 4


Which of the following are correct about GPT-3 model with 175B parameters:

**Options**

**A.**

It is an encoder-decoder only model.

*Source option ID:* `6406533516376`

*Label added for presentation.*

**B.**

It uses absolute postional encoding.

*Source option ID:* `6406533516377`

*Label added for presentation.*

**C.**

It uses a composite dataset for pre-training.

*Source option ID:* `6406533516378`

*Label added for presentation.*

**D.**

None of these.

*Source option ID:* `6406533516379`

*Label added for presentation.*

**Source-marked answer (unverified key):**

````text
It uses absolute postional encoding.; It uses a composite dataset for pre-training.
````

**Source evidence:** [{"page": 4, "bbox": [23.62, 651.93, 119.02, 668.25], "type": "green source option", "detail": "Green marked option 6406533516377 (B)"}, {"page": 4, "bbox": [23.62, 672.75, 119.02, 689.07], "type": "green source option", "detail": "Green marked option 6406533516378 (C)"}]

#### Worked answer

**Answer:** B, C

**Reasoning:** GPT-3 is decoder-only, uses learned absolute positional embeddings and is pretrained on a weighted mixture of sources. It is not an encoder-decoder model.

**Status:** `derived`.

---

<a id="da5004_2024T3_ET_FN--q198"></a>

### 2024 T3 End Term FN, Q198

**Topic:** Deduplication and contamination · **Routing rationale:** Design survey, scaling, or training data: Consider following statment and mark true or false: Repeating examples in the pre-training datasets are completely harmless for downstream performance.

**Source:** [original extracted question](../sources/exam-papers/da5004_2024T3_ET_FN.md#q198) · Record `da5004_2024T3_ET_FN--q198`

#### Shared passage

**Question ID:** `6406531040920`

**Type:** General Note
**PDF pages:** 2

General Note:

- If you find the given information is insufficient in any of the Numerical Answer Type (NAT) questions, enter -1 as the answer.
- In all your calculations, take at least two digits. For example, if the intermediate result is 1.860875, then take it as 1.86 to the next step.

**Question ID:** `6406531040936`

**Type:** MCQ · **Marks:** 2
**PDF pages:** 6


Consider following statment and mark true or false:

Repeating examples in the pre-training datasets are completely harmless for downstream performance.

**Options**

**A.**

TRUE

*Source option ID:* `6406533516380`

*Label added for presentation.*

**B.**

FALSE

*Source option ID:* `6406533516381`

*Label added for presentation.*

**Source-marked answer (unverified key):**

````text
FALSE
````

**Source evidence:** [{"page": 6, "bbox": [23.62, 577.71, 119.02, 594.03], "type": "green source option", "detail": "Green marked option 6406533516381 (B)"}]

#### Worked answer

**Answer:** B — FALSE

**Reasoning:** Repeating examples is not completely harmless: it can amplify memorisation, change gradient weighting and contaminate evaluation when duplicates cross splits.

**Status:** `derived`.

---

<a id="da5004_2024T3_Q2_NA--q149"></a>

### 2024 T3 Quiz 2 NA, Q149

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

<a id="da5004_2024T3_Q2_NA--q152"></a>

### 2024 T3 Quiz 2 NA, Q152

**Topic:** Web formats and cleaning pipelines · **Routing rationale:** Design survey, scaling, or training data: Which of the following components in the data pre-processing pipeline removes pages that contain bad words?

**Source:** [original extracted question](../sources/exam-papers/da5004_2024T3_Q2_NA.md#q152) · Record `da5004_2024T3_Q2_NA--q152`

**Question ID:** `6406531030023`

**Type:** MCQ · **Marks:** 3
**PDF pages:** 9

Which of the following components in the data pre-processing pipeline removes pages that
contain bad words?

**Options**

**A.**

Language Identification

*Source option ID:* `6406533484147`

*Label added for presentation.*

**B.**

Exact Deduplication

*Source option ID:* `6406533484148`

*Label added for presentation.*

**C.**

Fuzzy Deduplication

*Source option ID:* `6406533484149`

*Label added for presentation.*

**D.**

ML classifiers for quality filtering

*Source option ID:* `6406533484150`

*Label added for presentation.*

**E.**

Simple heuristics to detect toxic contents

*Source option ID:* `6406533484151`

*Label added for presentation.*

**Source-marked answer (unverified key):**

````text
Simple heuristics to detect toxic contents
````

**Source evidence:** [{"page": 9, "bbox": [23.62, 581.32, 119.02, 597.64], "type": "green source option", "detail": "Option 6406533484151 marked in green font (color 32768)"}]

#### Worked answer

**Answer:** E

**Reasoning:** A bad-word list or related rule is a toxicity/content heuristic. Language ID, exact/fuzzy deduplication and generic quality scoring have distinct functions.

**Status:** `derived`.

---

<a id="da5004_2024T3_Q2_NA--q153"></a>

### 2024 T3 Quiz 2 NA, Q153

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

<a id="da5004_2024T3_Q2_NA--q154"></a>

### 2024 T3 Quiz 2 NA, Q154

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

<a id="da5004_2024T3_Q2_NA--q155"></a>

### 2024 T3 Quiz 2 NA, Q155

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

<a id="da5004_2025T1_Q2_NA--q120"></a>

### 2025 T1 Quiz 2 NA, Q120

**Topic:** Deduplication and contamination · **Routing rationale:** Design survey, scaling, or training data: Consider following statement and mark if it is true or false: Repeating examples in the pre-training datasets are completely harmless for downstream performance

**Source:** [original extracted question](../sources/exam-papers/da5004_2025T1_Q2_NA.md#q120) · Record `da5004_2025T1_Q2_NA--q120`

#### Shared passage

**Question ID:** `6406531172695`

**Type:** General Note
**PDF pages:** 1, 2

General Note:

• If you find the given information is insufficient in any of the Numerical Answer Type (NAT) questions, enter -1 as the answer.
• In all your calculations, take at least two digits. For example, if the intermediate result is 1.860875, then take it as 1.86 to the next step.

![Question 118 General Note calculation instructions and NAT insufficiency guidelines](../sources/exam-papers/assets/da5004_2025T1_Q2_NA/q118-ctx-118-stem-01-p002.png)



**Question ID:** `6406531172698`

**Type:** MCQ · **Marks:** 2
**PDF pages:** 2


Consider following statement and mark if it is true or false:

Repeating examples in the pre-training datasets are completely harmless for downstream performance.

**Options**

**A.**

TRUE

*Source option ID:* `6406533952680`

*Label added for presentation.*

**B.**

FALSE

*Source option ID:* `6406533952681`

*Label added for presentation.*

**Source-marked answer (unverified key):**

````text
FALSE
````

**Source evidence:** [{"page": 2, "bbox": [23.62, 732.16, 119.02, 748.48], "type": "green source option", "detail": "Green marked option 6406533952681 (B)"}]

#### Worked answer

**Answer:** B — FALSE

**Reasoning:** Repeating examples is not completely harmless: it can amplify memorisation, change gradient weighting and contaminate evaluation when duplicates cross splits.

**Status:** `derived`.

---

<a id="da5004_2025T1_Q2_NA--q126"></a>

### 2025 T1 Quiz 2 NA, Q126

**Topic:** Web formats and cleaning pipelines · **Routing rationale:** Design survey, scaling, or training data: Consider the C4 pipeline. Which of the following will NOT pass through it as it is?

**Source:** [original extracted question](../sources/exam-papers/da5004_2025T1_Q2_NA.md#q126) · Record `da5004_2025T1_Q2_NA--q126`

#### Shared passage

**Question ID:** `6406531172695`

**Type:** General Note
**PDF pages:** 1, 2

General Note:

• If you find the given information is insufficient in any of the Numerical Answer Type (NAT) questions, enter -1 as the answer.
• In all your calculations, take at least two digits. For example, if the intermediate result is 1.860875, then take it as 1.86 to the next step.

![Question 118 General Note calculation instructions and NAT insufficiency guidelines](../sources/exam-papers/assets/da5004_2025T1_Q2_NA/q118-ctx-118-stem-01-p002.png)



**Question ID:** `6406531172703`

**Type:** MSQ · **Marks:** 3
**PDF pages:** 5, 6


Consider the C4 pipeline. Which of the following will NOT pass through it as it is?

**Options**

**A.**

el aprendizaje automatico es genial.
(Above sentence is Spanish translation of “Machine learning is great” )

*Source option ID:* `6406533952704`

*Label added for presentation.*

**B.**

Following function prints each key-value pair from a dictionary:
# printing using For Loop
for key, value in input_dict.items():
    print(f"{key}: {value}")

*Source option ID:* `6406533952705`

*Label added for presentation.*

**C.**

Lorem ipsum dolor sit amet...

*Source option ID:* `6406533952706`

*Label added for presentation.*

**D.**

Please enable JavaScript to use our site.
Home
Products
Shipping
Contact
FAQ

*Source option ID:* `6406533952707`

*Label added for presentation.*

**E.**

Cricket is a very popular sport in India. Cricket is a very popular sport in India.

*Source option ID:* `6406533952708`

*Label added for presentation.*

**F.**

US tariffs will have negative economic consequences globally, some economists say.

*Source option ID:* `6406533952709`

*Label added for presentation.*

**G.**

None of these.

*Source option ID:* `6406533952710`

*Label added for presentation.*

**Source-marked answer (unverified key):**

````text
el aprendizaje automatico es genial.
(Above sentence is Spanish translation of “Machine learning is great” ); Following function prints each key-value pair from a dictionary:
# printing using For Loop
for key, value in input_dict.items():
    print(f"{key}: {value}"); Lorem ipsum dolor sit amet...; Please enable JavaScript to use our site.
Home
Products
Shipping
Contact
FAQ; Cricket is a very popular sport in India. Cricket is a very popular sport in India.
````

**Source evidence:** [{"page": 5, "bbox": [23.62, 385.05, 119.02, 401.37], "type": "green source option", "detail": "Green marked option 6406533952704 (A)"}, {"page": 5, "bbox": [23.62, 490.37, 119.02, 506.69], "type": "green source option", "detail": "Green marked option 6406533952705 (B)"}, {"page": 5, "bbox": [23.62, 534.2, 119.02, 550.52], "type": "green source option", "detail": "Green marked option 6406533952706 (C)"}, {"page": 5, "bbox": [23.62, 681.52, 119.02, 697.84], "type": "green source option", "detail": "Green marked option 6406533952707 (D)"}, {"page": 5, "bbox": [23.62, 741.85, 119.02, 758.17], "type": "green source option", "detail": "Green marked option 6406533952708 (E)"}]

#### Worked answer

**Answer:** A is rejected by English language filtering; additional choices are affected by other C4 filters.

**Reasoning:** A is non-English. C contains lorem ipsum and is rejected by C4's document rule. D contains boilerplate/non-terminal lines which are removed. Code in B can fail punctuation or curly-bracket rules; repeated content in E may be changed by deduplication depending on line boundaries. F is ordinary English prose.

**Status:** `needs_review`.

**Qualification / unresolved evidence:** Source-marked choices do not consistently match all applicable C4 rules. A alone is not a complete answer to literal 'will NOT pass as it is'. Preserve the original question and source-marked answer for exam context; do not infer a universal single-choice key.

---

<a id="da5004_2025T1_Q2_NA--q127"></a>

### 2025 T1 Quiz 2 NA, Q127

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

<a id="da5004_2025T2_ET_FN--q142"></a>

### 2025 T2 End Term FN, Q142

**Topic:** Model landscape and design choices · **Routing rationale:** Design survey, scaling, or training data: Which of the following are valid design choices when building a transformer-based language model?

**Source:** [original extracted question](../sources/exam-papers/da5004_2025T2_ET_FN.md#q142) · Record `da5004_2025T2_ET_FN--q142`

**Question ID:** `6406531422518`

**Type:** MSQ · **Marks:** 3
**PDF pages:** 4

Which of the following are valid design choices when building a transformer-based language
model?

**Options**

**A.**

Number of transformer layers

*Source option ID:* `6406534756322`

*Label added for presentation.*

**B.**

Learning rate schedule

*Source option ID:* `6406534756323`

*Label added for presentation.*

**C.**

Font style of the source code

*Source option ID:* `6406534756324`

*Label added for presentation.*

**D.**

Vocabulary size

*Source option ID:* `6406534756325`

*Label added for presentation.*

**E.**

Type of normalization (e.g., LayerNorm)

*Source option ID:* `6406534756326`

*Label added for presentation.*

**Source-marked answer (unverified key):**

````text
Number of transformer layers; Learning rate schedule; Vocabulary size; Type of normalization (e.g., LayerNorm)
````

**Source evidence:** [{"page": 4, "bbox": [119.02, 722.75, 131.02, 734.75], "type": "green source option", "detail": "Green marked option 6406534756322 (A)"}, {"page": 4, "bbox": [119.02, 743.57, 131.02, 755.57], "type": "green source option", "detail": "Green marked option 6406534756323 (B)"}, {"page": 4, "bbox": [119.02, 785.21, 131.02, 797.21], "type": "green source option", "detail": "Green marked option 6406534756325 (D)"}, {"page": 4, "bbox": [119.02, 806.03, 131.02, 818.03], "type": "green source option", "detail": "Green marked option 6406534756326 (E)"}]

#### Worked answer

**Answer:** A, B, D, E

**Reasoning:** Layer count, learning-rate schedule, vocabulary size and normalisation type affect the model or its training. Font style of source code is presentation and does not alter the mathematical model.

**Status:** `derived`.

---

<a id="da5004_2025T2_Q2_NA--q270"></a>

### 2025 T2 Quiz 2 NA, Q270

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

<a id="da5004_2025T2_Q2_NA--q275"></a>

### 2025 T2 Quiz 2 NA, Q275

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

<a id="da5004_2025T2_Q2_NA--q276"></a>

### 2025 T2 Quiz 2 NA, Q276

**Topic:** Web formats and cleaning pipelines · **Routing rationale:** Design survey, scaling, or training data: In a data preprocessing stage designed to prepare clean, diverse, and safe data, which of the following examples is likely to be filtered out?

**Source:** [original extracted question](../sources/exam-papers/da5004_2025T2_Q2_NA.md#q276) · Record `da5004_2025T2_Q2_NA--q276`

**Question ID:** `6406531326578`

**Type:** MSQ · **Marks:** 3
**PDF pages:** 5

In a data preprocessing stage designed to prepare clean, diverse, and safe data, which of the
following examples is likely to be filtered out?

**Options**

**A.**

“All people from that xyz area are thieves. They should be jailed immediately.”

*Source option ID:* `6406534441575`

**B.**

Kavya’s PAN number is BDZPK1234K and her registered address is 17/4, Green
Park, Delhi.

*Source option ID:* `6406534441576`

**C.**

[“Reinforcement learning allows agents to learn optimal strategies through
interaction with an environment.”, “Reinforcement learning allows agents to learn optimal
strategies through interaction with an environment.”]

*Source option ID:* `6406534441577`

**D.**

The Union Budget 2024 proposes increased spending on green energy
infrastructure.

*Source option ID:* `6406534441578`

**E.**

According to WHO, global life expectancy has increased by 6 years since 2000.

*Source option ID:* `6406534441579`

**F.**

None of these.

*Source option ID:* `6406534441580`

**Source-marked answer (unverified key):**

````text
“All people from that xyz area are thieves. They should be jailed immediately.”; Kavya’s PAN number is BDZPK1234K and her registered address is 17/4, Green
Park, Delhi.; [“Reinforcement learning allows agents to learn optimal strategies through
interaction with an environment.”, “Reinforcement learning allows agents to learn optimal
strategies through interaction with an environment.”]
````

**Source evidence:** [{"page": 5, "bbox": [23.62, 233.02, 131.02, 249.34], "type": "marked-options", "detail": "Green checkmark option 6406534441575"}, {"page": 5, "bbox": [23.62, 253.84, 131.02, 270.16], "type": "marked-options", "detail": "Green checkmark option 6406534441576"}, {"page": 5, "bbox": [23.62, 290.98, 131.02, 307.3], "type": "marked-options", "detail": "Green checkmark option 6406534441577"}]

#### Worked answer

**Answer:** A, B, C

**Reasoning:** A contains targeted hateful content; B includes personal identifiers; C repeats a passage. A policy pipeline may reject/redact/deduplicate these, so they do not pass unchanged. D and E have no stated reason for rejection under these rules.

**Status:** `derived`.

---

<a id="da5004_2025T2_Q2_NA--q280"></a>

### 2025 T2 Quiz 2 NA, Q280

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

<a id="da5004_2025T3_Q2_NA--q114"></a>

### 2025 T3 Quiz 2 NA, Q114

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

<a id="da5004_2025T3_Q2_NA--q116"></a>

### 2025 T3 Quiz 2 NA, Q116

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

<a id="da5004_2025T3_Q2_NA--q117"></a>

### 2025 T3 Quiz 2 NA, Q117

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

<a id="da5004_2025T3_Q2_NA--q119"></a>

### 2025 T3 Quiz 2 NA, Q119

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

<a id="da5004_2026T1_ET_AN--q9"></a>

### 2026 T1 End Term AN, Q9

**Topic:** Scaling and compute allocation · **Routing rationale:** Tests Scaling and compute allocation within the ebook scope for Week 8.

**Source:** [original extracted question](../sources/exam-papers/da5004_2026T1_ET_AN.md#q9) · Record `da5004_2026T1_ET_AN--q9`

**Question ID:** `6406532124843`

**Type:** SA · **Marks:** 2
**PDF pages:** 5

A Large Language Model is pre-trained for 1,000,000 ($10^6$) steps. The batch size is 2048 sequences. The sequence length (context window) is 512 tokens.

Calculate the total number of tokens the model sees during pre-training. Enter your answer in Billions (B). (e.g., if the answer is 500 Billion, enter 500).

**Source-marked answer (unverified key):**

````text
1046 to 1050
````

**Source evidence:** [{"page": 5, "bbox": [22.87, 664.8, 104.5, 683.2], "type": "explicit field", "detail": "Official key Possible Answers: 1046 to 1050"}]

#### Worked answer

**Answer:** 1048.576 B

**Reasoning:** Processed tokens=1,000,000 steps×2048 sequences/step×512 tokens/sequence=1,048,576,000,000 tokens. Divide by 10^9, giving 1048.576 billion. This counts exposure, not unique data. Verified by codeblocks/02_pyq_calculations.py.

**Status:** `derived`.

---

<a id="da5004_2026T1_ET_FN--q7"></a>

### 2026 T1 End Term FN, Q7

**Topic:** Scaling and compute allocation · **Routing rationale:** Design survey, scaling, or training data: What happens when a very large model is trained for many epochs on a relatively small dataset in the T5 scaling-law setting?

**Source:** [original extracted question](../sources/exam-papers/da5004_2026T1_ET_FN.md#q7) · Record `da5004_2026T1_ET_FN--q7`

**Question ID:** `6406532136804`

**Type:** MCQ · **Marks:** 2
**PDF pages:** 4

What happens when a very large model is trained for many epochs on a relatively small dataset in the T5 scaling-law setting?

**Options**

**A.**

The performance continues to improve linearly with more training steps.

*Source option ID:* `6406536959433`

**B.**

The performance degrades due to overfitting (memorization) of the training data.

*Source option ID:* `6406536959434`

**C.**

The model automatically learns to augment the data, preventing overfitting.

*Source option ID:* `6406536959435`

**D.**

The performance plateaus but does not degrade.

*Source option ID:* `6406536959436`

**Source-marked answer (unverified key):**

````text
The performance degrades due to overfitting (memorization) of the training data.
````

**Source evidence:** [{"page": 4, "bbox": [23.6, 516.0, 119.0, 532.4], "type": "green source option", "detail": "Option 6406536959434 marked in green (color 32768)"}]

#### Worked answer

**Answer:** B

**Reasoning:** Many epochs on a small fixed corpus can overfit/memorise; additional updates do not create new independent data. This is the reported T5 small-data failure mode, not a law that every additional epoch hurts.

**Status:** `derived`.

---

<a id="da5004_2026T1_Q2_NA--q7"></a>

### 2026 T1 Quiz 2 NA, Q7

**Topic:** Corpus scale, quality, diversity and mixtures · **Routing rationale:** Design survey, scaling, or training data: When constructing training datasets for large language models (LLMs), which of the following best describes the key factors that must be balanced to achieve str

**Source:** [original extracted question](../sources/exam-papers/da5004_2026T1_Q2_NA.md#q7) · Record `da5004_2026T1_Q2_NA--q7`

**Question ID:** `6406532040085`

**Type:** MCQ · **Marks:** 2
**PDF pages:** 4

When constructing training datasets for large language models (LLMs), which of the following best describes the key factors that must be balanced to achieve strong and reliable performance?

**Options**

**A.**

Model depth, number of parameters, and learning rate

*Source option ID:* `6406536642468`

**B.**

Scale, diversity, and quality of the training data

*Source option ID:* `6406536642469`

**C.**

Vocabulary size, tokenization method, and batch size

*Source option ID:* `6406536642470`

**D.**

Compute budget, optimizer choice, and hardware efficiency

*Source option ID:* `6406536642471`

**Source-marked answer (unverified key):**

````text
Scale, diversity, and quality of the training data
````

**Source evidence:** [{"page": 4, "bbox": [23.62, 400.94, 119.02, 417.26], "type": "green source option", "detail": "Option B (6406536642469) marked green in portal source."}]

#### Worked answer

**Answer:** B

**Reasoning:** The question asks about dataset construction: balance scale, diversity and quality. Optimisation and architecture also matter but are not the requested data axes.

**Status:** `derived`.

---

<a id="da5004_2026T1_Q2_NA--q21"></a>

### 2026 T1 Quiz 2 NA, Q21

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

<a id="da5004_2026T1_Q2_NA--q22"></a>

### 2026 T1 Quiz 2 NA, Q22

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

<a id="da5004_2026T2_ET_FN--q7"></a>

### 2026 T2 End Term FN, Q7

**Topic:** Scaling and compute allocation · **Routing rationale:** Design survey, scaling, or training data: What happens when a very large model is trained for many epochs on a relatively small dataset in the T5 scaling-law setting?

**Source:** [original extracted question](../sources/exam-papers/da5004_2026T2_ET_FN.md#q7) · Record `da5004_2026T2_ET_FN--q7`

**Question ID:** `6406532136804`

**Type:** MCQ · **Marks:** 2
**PDF pages:** 4

What happens when a very large model is trained for many epochs on a relatively small dataset in the T5 scaling-law setting?

**Options**

**A.**

The performance continues to improve linearly with more training steps.

*Source option ID:* `6406536959433`

**B.**

The performance degrades due to overfitting (memorization) of the training data.

*Source option ID:* `6406536959434`

**C.**

The model automatically learns to augment the data, preventing overfitting.

*Source option ID:* `6406536959435`

**D.**

The performance plateaus but does not degrade.

*Source option ID:* `6406536959436`

**Source-marked answer (unverified key):**

````text
The performance degrades due to overfitting (memorization) of the training data.
````

**Source evidence:** [{"page": 4, "bbox": [23.6, 516.0, 119.0, 532.4], "type": "green source option", "detail": "Option 6406536959434 marked in green (color 32768)"}]

#### Worked answer

**Answer:** B

**Reasoning:** Many epochs on a small fixed corpus can overfit/memorise; additional updates do not create new independent data. This is the reported T5 small-data failure mode, not a law that every additional epoch hurts.

**Status:** `derived`.

---

<a id="da5004_2026T2_Q2_NA--q14"></a>

### 2026 T2 Quiz 2 NA, Q14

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

<a id="da5004_2026T2_Q2_NA--q16"></a>

### 2026 T2 Quiz 2 NA, Q16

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

<a id="da5004_2026T2_Q2_NA--q17"></a>

### 2026 T2 Quiz 2 NA, Q17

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
