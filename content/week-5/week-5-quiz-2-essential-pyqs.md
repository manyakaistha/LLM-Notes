---
title: "Week 5 — Quiz 2 Essential PYQs"
week: 5
status: complete
map: "[[Knowledge-Map]]"
parent: "[[week-5-notes]]"
tags: [llm/week-05, llm/quiz-2, llm/pyq]
---

# Week 5 — Quiz 2 Essential PYQs

**Navigation:** [Quiz 2 study route](../quiz-2-priority-sets.md) · [Full notes](week-5-notes.md) · [Revision sheet](week-5-exam-focused-notes.md) · [Full PYQ bank](week-5-exam-questions.md)

This set contains **24 actual Quiz 2 questions**, selected for coverage of the week’s syllabus and recurring question types. Every entry preserves the original question, any shared passage and source image, plus the bank’s independently derived working. These questions are a study sample, not a promise of exam coverage. Quiz 2 is cumulative from weeks 1 to 8, so revise weeks 1–4 as well. Week 6 has no taught material.

Source-marked responses are extraction evidence; worked answers are derived study aids. Read any qualification beside the answer.

## Coverage and order

| Topic | Selected questions |
| :--- | ---: |
| Byte-pair encoding | 11 |
| Token granularity and vocabulary trade-offs | 4 |
| Tokenizer/model pipeline | 2 |
| Unigram language models and SentencePiece | 3 |
| WordPiece association scores | 4 |

Work through the numbered questions below without looking at the answers, then check the reasoning. Related multi-part questions retain their original passages.

## Questions and worked answers

<a id="da5004_2025T1_Q2_NA--q119"></a>

### 1. 2025 T1 Quiz 2 NA, Q119

**Topic:** Token granularity and vocabulary trade-offs · **Routing rationale:** Tokenization and vocabulary: Consider following assertion and reason pair: Assertion: A small vocabulary is desirable, as it reduces the size of the embedding matrix. Reason: Decreasing the

**Source:** [original extracted question](../sources/exam-papers/da5004_2025T1_Q2_NA.md#q119) · Record `da5004_2025T1_Q2_NA--q119`

#### Shared passage

**Question ID:** `6406531172695`

**Type:** General Note
**PDF pages:** 1, 2

General Note:

• If you find the given information is insufficient in any of the Numerical Answer Type (NAT) questions, enter -1 as the answer.
• In all your calculations, take at least two digits. For example, if the intermediate result is 1.860875, then take it as 1.86 to the next step.

![Question 118 General Note calculation instructions and NAT insufficiency guidelines](../sources/exam-papers/assets/da5004_2025T1_Q2_NA/q118-ctx-118-stem-01-p002.png)



**Question ID:** `6406531172696`

**Type:** MCQ · **Marks:** 2
**PDF pages:** 2


Consider following assertion and reason pair:

Assertion: A small vocabulary is desirable, as it reduces the size of the embedding matrix.
Reason: Decreasing the size of the vocabulary increases the number of tokens in the input.

**Options**

**A.**

Assertion and Reason are both true and Reason is a correct explanation of Assertion.

*Source option ID:* `6406533952673`

*Label added for presentation.*

**B.**

Assertion and Reason are both true and Reason is not a correct explanation of Assertion.

*Source option ID:* `6406533952674`

*Label added for presentation.*

**C.**

Assertion is true but Reason is false.

*Source option ID:* `6406533952675`

*Label added for presentation.*

**D.**

Assertion is false but Reason is true.

*Source option ID:* `6406533952676`

*Label added for presentation.*

**Source-marked answer (unverified key):**

````text
Assertion is false but Reason is true.
````

**Source evidence:** [{"page": 2, "bbox": [23.62, 521.14, 119.02, 537.46], "type": "green source option", "detail": "Green marked option 6406533952676 (D)"}]

#### Worked answer

**Answer:** Assertion is false but Reason is true.

**Reasoning:** A larger vocabulary increases embedding/output-table cost; a smaller one increases token count and attention work. Word coverage, multilingual allocation, and rare-token statistics are additional design constraints.

**Status:** `derived`.

---

---

<a id="da5004_2025T2_Q2_NA--q269"></a>

### 2. 2025 T2 Quiz 2 NA, Q269

**Topic:** Token granularity and vocabulary trade-offs · **Routing rationale:** Tokenization and vocabulary: What is a primary motivation for using subword tokenization (like BPE or WordPiece) instead of word-level tokenization in transformers?

**Source:** [original extracted question](../sources/exam-papers/da5004_2025T2_Q2_NA.md#q269) · Record `da5004_2025T2_Q2_NA--q269`

**Question ID:** `6406531326571`

**Type:** MCQ · **Marks:** 2
**PDF pages:** 2

What is a primary motivation for using subword tokenization (like BPE or WordPiece) instead of
word-level tokenization in transformers?

**Options**

**A.**

It increases vocabulary size exponentially

*Source option ID:* `6406534441547`

**B.**

It completely eliminates the need for a tokenizer

*Source option ID:* `6406534441548`

**C.**

It helps handle out-of-vocabulary words more effectively

*Source option ID:* `6406534441549`

**D.**

It prevents the model from needing positional encoding

*Source option ID:* `6406534441550`

**Source-marked answer (unverified key):**

````text
It helps handle out-of-vocabulary words more effectively
````

**Source evidence:** [{"page": 2, "bbox": [23.62, 191.38, 131.02, 207.7], "type": "marked-options", "detail": "Green checkmark option 6406534441549"}]

#### Worked answer

**Answer:** It helps handle out-of-vocabulary words more effectively

**Reasoning:** Apply only the provided vocabulary/merge information to the input from left to right, respecting complete coverage and the stated segmentation convention. For Unigram/Viterbi items, sum the supplied log-probabilities on each valid path and choose the largest total.

**Status:** `derived`.

---

---

<a id="da5004_2026T1_Q2_NA--q19"></a>

### 3. 2026 T1 Quiz 2 NA, Q19

**Topic:** Token granularity and vocabulary trade-offs · **Routing rationale:** Tokenization and vocabulary: What is a major disadvantage of character-level tokenization?

**Source:** [original extracted question](../sources/exam-papers/da5004_2026T1_Q2_NA.md#q19) · Record `da5004_2026T1_Q2_NA--q19`

**Question ID:** `6406532040076`

**Type:** MCQ · **Marks:** 3
**PDF pages:** 10

What is a major disadvantage of character-level tokenization?

**Options**

**A.**

Character-level tokenization cannot represent punctuation marks or special symbols

*Source option ID:* `6406536642439`

**B.**

It has very large vocabulary size because each word is broken into multiple characters

*Source option ID:* `6406536642440`

**C.**

It produces much longer input sequences which increases computational cost.

*Source option ID:* `6406536642441`

**D.**

It fails to capture morphological patterns such as prefixes and suffixes, reducing the model's ability to understand word structure

*Source option ID:* `6406536642442`

**Source-marked answer (unverified key):**

````text
It produces much longer input sequences which increases computational cost.
````

**Source evidence:** [{"page": 10, "bbox": [23.62, 764.54, 119.02, 780.86], "type": "green source option", "detail": "Option C (6406536642441) marked green in portal source."}]

#### Worked answer

**Answer:** It produces much longer input sequences which increases computational cost.

**Reasoning:** Apply only the provided vocabulary/merge information to the input from left to right, respecting complete coverage and the stated segmentation convention. For Unigram/Viterbi items, sum the supplied log-probabilities on each valid path and choose the largest total.

**Status:** `derived`.

---

---

<a id="da5004_2025T1_Q2_NA--q121"></a>

### 4. 2025 T1 Quiz 2 NA, Q121

**Topic:** Tokenizer/model pipeline · **Routing rationale:** Tokenization and vocabulary: What is the order of the language modeling pipeline?

**Source:** [original extracted question](../sources/exam-papers/da5004_2025T1_Q2_NA.md#q121) · Record `da5004_2025T1_Q2_NA--q121`

#### Shared passage

**Question ID:** `6406531172695`

**Type:** General Note
**PDF pages:** 1, 2

General Note:

• If you find the given information is insufficient in any of the Numerical Answer Type (NAT) questions, enter -1 as the answer.
• In all your calculations, take at least two digits. For example, if the intermediate result is 1.860875, then take it as 1.86 to the next step.

![Question 118 General Note calculation instructions and NAT insufficiency guidelines](../sources/exam-papers/assets/da5004_2025T1_Q2_NA/q118-ctx-118-stem-01-p002.png)



**Question ID:** `6406531172697`

**Type:** MCQ · **Marks:** 3
**PDF pages:** 3


What is the order of the language modeling pipeline?

**Options**

**A.**

First, the model, which handles text and returns raw predictions. The tokenizer then makes sense of these predictions and converts them back to text when needed.

*Source option ID:* `6406533952677`

*Label added for presentation.*

**B.**

First, the tokenizer, which handles text and returns IDs. The model handles these IDs and outputs a prediction, which can be some text.

*Source option ID:* `6406533952678`

*Label added for presentation.*

**C.**

The tokenizer handles text and returns IDs. The model handles these IDs and outputs a prediction. The tokenizer can then be used once again to convert these predictions back to some text.

*Source option ID:* `6406533952679`

*Label added for presentation.*

**Source-marked answer (unverified key):**

````text
The tokenizer handles text and returns IDs. The model handles these IDs and outputs a prediction. The tokenizer can then be used once again to convert these predictions back to some text.
````

**Source evidence:** [{"page": 3, "bbox": [23.62, 207.7, 119.02, 224.02], "type": "green source option", "detail": "Green marked option 6406533952679 (C)"}]

#### Worked answer

**Answer:** The tokenizer handles text and returns IDs. The model handles these IDs and outputs a prediction. The tokenizer can then be used once again to convert these predictions back to some text.

**Reasoning:** Raw text is normalized/pre-tokenized and converted to token IDs; the model maps IDs to predictions; decoding maps predicted IDs back to text.

**Status:** `derived`.

---

---

<a id="da5004_2024T3_Q2_NA--q148"></a>

### 5. 2024 T3 Quiz 2 NA, Q148

**Topic:** Tokenizer/model pipeline · **Routing rationale:** Tokenization and vocabulary: Which of the following represent(s) the normalization step(s) in building a tokenizer for the English language?

**Source:** [original extracted question](../sources/exam-papers/da5004_2024T3_Q2_NA.md#q148) · Record `da5004_2024T3_Q2_NA--q148`

**Question ID:** `6406531030019`

**Type:** MSQ · **Marks:** 2
**PDF pages:** 7

Which of the following represent(s) the normalization step(s) in building a tokenizer for the English
language?

**Options**

**A.**

removing accents from characters.

*Source option ID:* `6406533484128`

*Label added for presentation.*

**B.**

converting upper case letters to small case letters.

*Source option ID:* `6406533484129`

*Label added for presentation.*

**C.**

assigning integers to tokens.

*Source option ID:* `6406533484130`

*Label added for presentation.*

**D.**

splitting a sentence by whitespaces.

*Source option ID:* `6406533484131`

*Label added for presentation.*

**E.**

the final post-processing step where the tokenizer adds the special tokens.

*Source option ID:* `6406533484132`

*Label added for presentation.*

**F.**

none of these.

*Source option ID:* `6406533484133`

*Label added for presentation.*

**Source-marked answer (unverified key):**

````text
removing accents from characters. / converting upper case letters to small case letters.
````

**Source evidence:** [{"page": 7, "bbox": [23.62, 526.12, 119.02, 558.94], "type": "green source option", "detail": "Options 6406533484128 and 6406533484129 marked in green font (color 32768)"}]

#### Worked answer

**Answer:** removing accents from characters. / converting upper case letters to small case letters.

**Reasoning:** Apply only the provided vocabulary/merge information to the input from left to right, respecting complete coverage and the stated segmentation convention. For Unigram/Viterbi items, sum the supplied log-probabilities on each valid path and choose the largest total.

**Status:** `derived`.

---

---

<a id="da5004_2024T1_Q2_NA--q134"></a>

### 6. 2024 T1 Quiz 2 NA, Q134

**Topic:** Byte-pair encoding · **Routing rationale:** Tokenization and vocabulary: What is the size of the vocabulary built by the Team C?

**Source:** [original extracted question](../sources/exam-papers/da5004_2024T1_Q2_NA.md#q134) · Record `da5004_2024T1_Q2_NA--q134`

#### Shared passage

**Question ID:** `640653766127`

**Type:** Comprehension
**PDF pages:** 2, 3

Three teams, namely A, B, and C, decided to use a GPT model with two decoder layers with the following configuration:

- length of context window ($T$) = 1024
- number of heads $n_h = 8$
- $d_{\text{model}} = 512$
- $d_{\text{ff}} = 4 * d_{\text{model}}$
- $d_q = d_k = d_v = \frac{d_{\text{model}}}{n_h}$
- The weights of the embedding layer and the output layer are shared (tied)

They train the model on the pre-training dataset containing one million words after applying normalization and pre-tokenization (using white space as a delimiter). Moreover, the dataset has no duplicate sentences and no upper-case letters or words. Suppose the team prefers to use the BPE tokenizer to build the vocabulary and subsequently use that to train the model. The base vocabulary contains lowercase alphabets (a to z), digits (0 to 9) and special tokens [unk], [go] and [end].

- Team A uses base vocabulary
- Team B takes the vocabulary from team A and does 500 merges
- Team C takes the vocabulary from the team B and does additional 500 merges

Based on the above data answer the given subquestions.

![GPT decoder configuration specifications, pre-training corpus properties, base vocabulary, and BPE merge setup for Teams A, B, and C](../sources/exam-papers/assets/da5004_2024T1_Q2_NA/ctx-134-137-passage-01-p003.png)



**Question ID:** `640653766128`

**Type:** SA · **Marks:** 3
**PDF pages:** 3, 4


What is the size of the vocabulary built by the Team C?

**Source-marked answer (unverified key):**

````text
1039
````

**Source evidence:** [{"page": 4, "bbox": [22.87, 95.0, 118.27, 120.0], "type": "explicit field", "detail": "Possible Answers: 1039"}]

#### Worked answer

**Answer:** 1039

**Reasoning:** Base vocabulary 26+10+3=39. Team C adds Team B's 500 plus 500 further merges: 39+1,000=1,039.

**Status:** `derived`.

---

---

<a id="da5004_2024T1_Q2_NA--q136"></a>

### 7. 2024 T1 Quiz 2 NA, Q136

**Topic:** Token granularity and vocabulary trade-offs · **Routing rationale:** Tokenization and vocabulary: Assume that the word “acrophobia” is not present in the vocabulary, then which of the following tokenizer(s) is(are) guaranteed to tokenize this word into sub-w

**Source:** [original extracted question](../sources/exam-papers/da5004_2024T1_Q2_NA.md#q136) · Record `da5004_2024T1_Q2_NA--q136`

#### Shared passage

**Question ID:** `640653766127`

**Type:** Comprehension
**PDF pages:** 2, 3

Three teams, namely A, B, and C, decided to use a GPT model with two decoder layers with the following configuration:

- length of context window ($T$) = 1024
- number of heads $n_h = 8$
- $d_{\text{model}} = 512$
- $d_{\text{ff}} = 4 * d_{\text{model}}$
- $d_q = d_k = d_v = \frac{d_{\text{model}}}{n_h}$
- The weights of the embedding layer and the output layer are shared (tied)

They train the model on the pre-training dataset containing one million words after applying normalization and pre-tokenization (using white space as a delimiter). Moreover, the dataset has no duplicate sentences and no upper-case letters or words. Suppose the team prefers to use the BPE tokenizer to build the vocabulary and subsequently use that to train the model. The base vocabulary contains lowercase alphabets (a to z), digits (0 to 9) and special tokens [unk], [go] and [end].

- Team A uses base vocabulary
- Team B takes the vocabulary from team A and does 500 merges
- Team C takes the vocabulary from the team B and does additional 500 merges

Based on the above data answer the given subquestions.

![GPT decoder configuration specifications, pre-training corpus properties, base vocabulary, and BPE merge setup for Teams A, B, and C](../sources/exam-papers/assets/da5004_2024T1_Q2_NA/ctx-134-137-passage-01-p003.png)



**Question ID:** `640653766130`

**Type:** MSQ · **Marks:** 4
**PDF pages:** 4, 5


Assume that the word “acrophobia” is not present in the vocabulary, then which of the following
tokenizer(s) is(are) guaranteed to tokenize this word into sub-words units (i.e., it does not return
[unk] token)

**Options**

**A.**

The tokenizer used by the team A

*Source option ID:* `6406532564125`

**B.**

the tokenizer used by the team B

*Source option ID:* `6406532564126`

**C.**

the tokenizer used by the team C

*Source option ID:* `6406532564127`

**D.**

None of the given options

*Source option ID:* `6406532564128`

**Source-marked answer (unverified key):**

````text
The tokenizer used by the team A, the tokenizer used by the team B, the tokenizer used by the team C
````

**Source evidence:** [{"page": 4, "bbox": [22.87, 766.0, 118.27, 782.0], "type": "green source option", "detail": "Option 6406532564125 marked with green color 32768"}, {"page": 4, "bbox": [22.87, 802.0, 118.27, 818.0], "type": "green source option", "detail": "Option 6406532564126 marked with green color 32768"}, {"page": 5, "bbox": [22.87, 30.0, 118.27, 46.0], "type": "green source option", "detail": "Option 6406532564127 marked with green color 32768"}]

#### Worked answer

**Answer:** The tokenizer used by the team A, the tokenizer used by the team B, the tokenizer used by the team C

**Reasoning:** Each tokenizer retains the alphabetic base symbols; BPE merges add longer units without deleting the character fallback. The unseen word can therefore be composed from known characters rather than requiring [unk].

**Status:** `derived`.

---

---

<a id="da5004_2025T2_Q2_NA--q271"></a>

### 8. 2025 T2 Quiz 2 NA, Q271

**Topic:** Byte-pair encoding · **Routing rationale:** Tokenization and vocabulary: Consider the Following Assertion and Reason pair : Assertion : In Byte Pair Encoding (BPE), each merge operation adds exactly one new token to the vocabulary. R

**Source:** [original extracted question](../sources/exam-papers/da5004_2025T2_Q2_NA.md#q271) · Record `da5004_2025T2_Q2_NA--q271`

**Question ID:** `6406531326573`

**Type:** MCQ · **Marks:** 2
**PDF pages:** 2

Consider the Following Assertion and Reason pair :
Assertion : In Byte Pair Encoding (BPE), each merge operation adds exactly one new token to the
vocabulary.
Reason : BPE helps reduce the size of the initial vocabulary by merging the most frequent tokens.

**Options**

**A.**

Both Assertion and Reason are true, and Reason is the correct explanation of
Assertion.

*Source option ID:* `6406534441555`

**B.**

Both Assertion and Reason are true, but Reason is not the correct explanation
of Assertion.

*Source option ID:* `6406534441556`

**C.**

Assertion is true, but Reason is false.

*Source option ID:* `6406534441557`

**D.**

Assertion is false, but Reason is true.

*Source option ID:* `6406534441558`

**Source-marked answer (unverified key):**

````text
Assertion is true, but Reason is false.
````

**Source evidence:** [{"page": 2, "bbox": [23.62, 696.7, 131.02, 713.02], "type": "marked-options", "detail": "Green checkmark option 6406534441557"}]

#### Worked answer

**Answer:** Assertion is true, but Reason is false.

**Reasoning:** A merge introduces one concatenated token; it does not by itself shrink the vocabulary or reduce the embedding table. The vocabulary grows by one per merge.

**Status:** `derived`.

---

---

<a id="da5004_2024T3_Q2_NA--q140"></a>

### 9. 2024 T3 Quiz 2 NA, Q140

**Topic:** Byte-pair encoding · **Routing rationale:** Tokenization and vocabulary: How many tokens are there in the initial vocabulary?

**Source:** [original extracted question](../sources/exam-papers/da5004_2024T3_Q2_NA.md#q140) · Record `da5004_2024T3_Q2_NA--q140`

#### Shared passage

**Question ID:** `6406531030009`

**Type:** Comprehension
**PDF pages:** 3

Consider the following dictionary with the number of word occurrences in a corpus:

$$w_0 = \{ \text{"deeper"}: 5, \text{"keener"}: 6, \text{"sweeter"}: 7 \}$$

Note: Append identifier /special symbol &lt;/w&gt; to each word at the end.

You will be learning a byte pair encoding, answer the given subquestions in that context:

![Corpus word dictionary with occurrence counts and BPE special end-of-word token instruction for Questions 140 to 145](../sources/exam-papers/assets/da5004_2024T3_Q2_NA/ctx-140-145-passage-01-p003.png)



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



**Question ID:** `6406531030010`

**Type:** SA · **Marks:** 2
**PDF pages:** 3


How many tokens are there in the initial vocabulary?

**Source-marked answer (unverified key):**

````text
10
````

**Source evidence:** [{"page": 3, "bbox": [22.87, 720.0, 100.0, 740.0], "type": "explicit field", "detail": "Possible Answers: 10"}]

#### Worked answer

**Answer:** 10

**Reasoning:** Unique letters across deeper,keener,sweeter are d,e,p,r,k,n,s,w,t (9); add &lt;/w&gt; for 10.

**Status:** `derived`.

---

---

<a id="da5004_2024T3_Q2_NA--q141"></a>

### 10. 2024 T3 Quiz 2 NA, Q141

**Topic:** Byte-pair encoding · **Routing rationale:** Tokenization and vocabulary: Which of the following pairs has the least frequency before any merge?

**Source:** [original extracted question](../sources/exam-papers/da5004_2024T3_Q2_NA.md#q141) · Record `da5004_2024T3_Q2_NA--q141`

#### Shared passage

**Question ID:** `6406531030009`

**Type:** Comprehension
**PDF pages:** 3

Consider the following dictionary with the number of word occurrences in a corpus:

$$w_0 = \{ \text{"deeper"}: 5, \text{"keener"}: 6, \text{"sweeter"}: 7 \}$$

Note: Append identifier /special symbol &lt;/w&gt; to each word at the end.

You will be learning a byte pair encoding, answer the given subquestions in that context:

![Corpus word dictionary with occurrence counts and BPE special end-of-word token instruction for Questions 140 to 145](../sources/exam-papers/assets/da5004_2024T3_Q2_NA/ctx-140-145-passage-01-p003.png)



**Question ID:** `6406531030011`

**Type:** MCQ · **Marks:** 3
**PDF pages:** 3, 4


Which of the following pairs has the least frequency before any merge?

**Options**

**A.**

('r', '&lt;/w&gt;')

![Question 141 Option A pair ('r', '&lt;/w&gt;')](../sources/exam-papers/assets/da5004_2024T3_Q2_NA/q141-q141-option-a-01-p004.png)


*Source option ID:* `6406533484116`

*Label added for presentation.*

**B.**

('w', 'e')

![Question 141 Option B pair ('w', 'e')](../sources/exam-papers/assets/da5004_2024T3_Q2_NA/q141-q141-option-b-01-p004.png)


*Source option ID:* `6406533484117`

*Label added for presentation.*

**C.**

('p', 'e')

![Question 141 Option C pair ('p', 'e')](../sources/exam-papers/assets/da5004_2024T3_Q2_NA/q141-q141-option-c-01-p004.png)


*Source option ID:* `6406533484118`

*Label added for presentation.*

**D.**

('e', 'n')

![Question 141 Option D pair ('e', 'n')](../sources/exam-papers/assets/da5004_2024T3_Q2_NA/q141-q141-option-d-01-p004.png)


*Source option ID:* `6406533484119`

*Label added for presentation.*

**E.**

('e', 'r')

![Question 141 Option E pair ('e', 'r')](../sources/exam-papers/assets/da5004_2024T3_Q2_NA/q141-q141-option-e-01-p004.png)


*Source option ID:* `6406533484120`

*Label added for presentation.*

**F.**

None of these.

![Question 141 Option F None of these](../sources/exam-papers/assets/da5004_2024T3_Q2_NA/q141-q141-option-f-01-p004.png)


*Source option ID:* `6406533484121`

*Label added for presentation.*

**Source-marked answer (unverified key):**

````text
('p', 'e')
````

**Source evidence:** [{"page": 4, "bbox": [23.62, 155.79, 119.02, 177.54], "type": "green source option", "detail": "Option 6406533484118 marked in green font (color 32768)"}]

#### Worked answer

**Answer:** ('p', 'e')

**Reasoning:** Weighted pair counts: r&lt;/w&gt;=18, we=7, pe=5, en=6, er=18. Minimum is pe=5.

**Status:** `derived`.

---

---

<a id="da5004_2024T3_Q2_NA--q142"></a>

### 11. 2024 T3 Quiz 2 NA, Q142

**Topic:** Byte-pair encoding · **Routing rationale:** Tokenization and vocabulary: What is the most frequent byte-pair before the very first merge? Say the most frequent byte pair is (‘a’,‘b’), then enter “ab” (without quotes and white spaces)

**Source:** [original extracted question](../sources/exam-papers/da5004_2024T3_Q2_NA.md#q142) · Record `da5004_2024T3_Q2_NA--q142`

#### Shared passage

**Question ID:** `6406531030009`

**Type:** Comprehension
**PDF pages:** 3

Consider the following dictionary with the number of word occurrences in a corpus:

$$w_0 = \{ \text{"deeper"}: 5, \text{"keener"}: 6, \text{"sweeter"}: 7 \}$$

Note: Append identifier /special symbol &lt;/w&gt; to each word at the end.

You will be learning a byte pair encoding, answer the given subquestions in that context:

![Corpus word dictionary with occurrence counts and BPE special end-of-word token instruction for Questions 140 to 145](../sources/exam-papers/assets/da5004_2024T3_Q2_NA/ctx-140-145-passage-01-p003.png)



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



**Question ID:** `6406531030012`

**Type:** SA · **Marks:** 3
**PDF pages:** 4


What is the most frequent byte-pair before the very first merge? Say the most frequent byte pair is
(‘a’,‘b’), then enter “ab” (without quotes and white spaces). If there is a tie between two or more
candidates, pick the one that occurs first in the original vocabulary.

**Source-marked answer (unverified key):**

````text
ee
````

**Source evidence:** [{"page": 4, "bbox": [22.87, 540.0, 100.0, 560.0], "type": "explicit field", "detail": "Possible Answers: ee"}]

#### Worked answer

**Answer:** ee

**Reasoning:** ee count=5+6+7=18; er also totals 18. In original scan order ee appears first, so choose ee.

**Status:** `derived`.

---

---

<a id="da5004_2024T3_Q2_NA--q143"></a>

### 12. 2024 T3 Quiz 2 NA, Q143

**Topic:** Byte-pair encoding · **Routing rationale:** Tokenization and vocabulary: What is the frequency of the most frequent byte-pair before the very first merge?

**Source:** [original extracted question](../sources/exam-papers/da5004_2024T3_Q2_NA.md#q143) · Record `da5004_2024T3_Q2_NA--q143`

#### Shared passage

**Question ID:** `6406531030009`

**Type:** Comprehension
**PDF pages:** 3

Consider the following dictionary with the number of word occurrences in a corpus:

$$w_0 = \{ \text{"deeper"}: 5, \text{"keener"}: 6, \text{"sweeter"}: 7 \}$$

Note: Append identifier /special symbol &lt;/w&gt; to each word at the end.

You will be learning a byte pair encoding, answer the given subquestions in that context:

![Corpus word dictionary with occurrence counts and BPE special end-of-word token instruction for Questions 140 to 145](../sources/exam-papers/assets/da5004_2024T3_Q2_NA/ctx-140-145-passage-01-p003.png)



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



**Question ID:** `6406531030013`

**Type:** SA · **Marks:** 2
**PDF pages:** 4, 5


What is the frequency of the most frequent byte-pair before the very first merge?

**Source-marked answer (unverified key):**

````text
18
````

**Source evidence:** [{"page": 5, "bbox": [22.87, 16.75, 100.0, 35.0], "type": "explicit field", "detail": "Possible Answers: 18"}]

#### Worked answer

**Answer:** 18

**Reasoning:** The tied maxima ee and er each have weighted count 18; first-in-order tie choice is ee, frequency 18.

**Status:** `derived`.

---

---

<a id="da5004_2024T3_Q2_NA--q145"></a>

### 13. 2024 T3 Quiz 2 NA, Q145

**Topic:** Byte-pair encoding · **Routing rationale:** Tokenization and vocabulary: After the first merge, how many tokens are there in the updated vocabulary?

**Source:** [original extracted question](../sources/exam-papers/da5004_2024T3_Q2_NA.md#q145) · Record `da5004_2024T3_Q2_NA--q145`

#### Shared passage

**Question ID:** `6406531030009`

**Type:** Comprehension
**PDF pages:** 3

Consider the following dictionary with the number of word occurrences in a corpus:

$$w_0 = \{ \text{"deeper"}: 5, \text{"keener"}: 6, \text{"sweeter"}: 7 \}$$

Note: Append identifier /special symbol &lt;/w&gt; to each word at the end.

You will be learning a byte pair encoding, answer the given subquestions in that context:

![Corpus word dictionary with occurrence counts and BPE special end-of-word token instruction for Questions 140 to 145](../sources/exam-papers/assets/da5004_2024T3_Q2_NA/ctx-140-145-passage-01-p003.png)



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



**Question ID:** `6406531030015`

**Type:** SA · **Marks:** 2
**PDF pages:** 5


After the first merge, how many tokens are there in the updated vocabulary?

**Source-marked answer (unverified key):**

````text
11
````

**Source evidence:** [{"page": 5, "bbox": [22.87, 430.0, 100.0, 450.0], "type": "explicit field", "detail": "Possible Answers: 11"}]

#### Worked answer

**Answer:** 11

**Reasoning:** Initial vocabulary 10; one merge adds one type and removes none: 10+1=11.

**Status:** `derived`.

---

---

<a id="da5004_2025T1_Q2_NA--q133"></a>

### 14. 2025 T1 Quiz 2 NA, Q133

**Topic:** Byte-pair encoding · **Routing rationale:** Tokenization and vocabulary: What is the minimum number of merges, after which there is a token with exactly 3 English letters?

**Source:** [original extracted question](../sources/exam-papers/da5004_2025T1_Q2_NA.md#q133) · Record `da5004_2025T1_Q2_NA--q133`

#### Shared passage

**Question ID:** `6406531172695`

**Type:** General Note
**PDF pages:** 1, 2

General Note:

• If you find the given information is insufficient in any of the Numerical Answer Type (NAT) questions, enter -1 as the answer.
• In all your calculations, take at least two digits. For example, if the intermediate result is 1.860875, then take it as 1.86 to the next step.

![Question 118 General Note calculation instructions and NAT insufficiency guidelines](../sources/exam-papers/assets/da5004_2025T1_Q2_NA/q118-ctx-118-stem-01-p002.png)



#### Shared passage

**Question ID:** `6406531172707`

**Type:** Comprehension
**PDF pages:** 7, 8


Consider the following dictionary with the number of word occurrences in a corpus:

```python
wo = {
    "taught": 2,
    "laughter": 1,
    "drought": 4,
    "tough": 5
}
```

Note: Append `</w>` to each word at the end. You will have to do BPE merges on this dictionary to answer the following questions.

![Byte Pair Encoding (BPE) corpus dictionary of word occurrences and initial tokenization rules](../sources/exam-papers/assets/da5004_2025T1_Q2_NA/ctx-130-136-passage-01-p008.png)



**Question ID:** `6406531172711`

**Type:** SA · **Marks:** 3
**PDF pages:** 9


What is the minimum number of merges, after which there is a token with exactly 3 English
letters?

**Source-marked answer (unverified key):**

````text
2
````

**Source evidence:** [{"page": 9, "bbox": [22.87, 452.19, 29.59, 470.55], "type": "explicit field", "detail": "Possible Answers: 2"}]

#### Worked answer

**Answer:** 2

**Reasoning:** Merge 1 forms ug (2 letters); merge 2 forms ugh (3 letters); minimum=2.

**Status:** `derived`.

---

---

<a id="da5004_2025T1_Q2_NA--q134"></a>

### 15. 2025 T1 Quiz 2 NA, Q134

**Topic:** Byte-pair encoding · **Routing rationale:** Tokenization and vocabulary: Which pair will be merged in the third merge? Say the pair is (‘ab’,‘c’), then enter “abc” (without quotes and white spaces). If there is a tie between two or m

**Source:** [original extracted question](../sources/exam-papers/da5004_2025T1_Q2_NA.md#q134) · Record `da5004_2025T1_Q2_NA--q134`

#### Shared passage

**Question ID:** `6406531172695`

**Type:** General Note
**PDF pages:** 1, 2

General Note:

• If you find the given information is insufficient in any of the Numerical Answer Type (NAT) questions, enter -1 as the answer.
• In all your calculations, take at least two digits. For example, if the intermediate result is 1.860875, then take it as 1.86 to the next step.

![Question 118 General Note calculation instructions and NAT insufficiency guidelines](../sources/exam-papers/assets/da5004_2025T1_Q2_NA/q118-ctx-118-stem-01-p002.png)



#### Shared passage

**Question ID:** `6406531172707`

**Type:** Comprehension
**PDF pages:** 7, 8


Consider the following dictionary with the number of word occurrences in a corpus:

```python
wo = {
    "taught": 2,
    "laughter": 1,
    "drought": 4,
    "tough": 5
}
```

Note: Append `</w>` to each word at the end. You will have to do BPE merges on this dictionary to answer the following questions.

![Byte Pair Encoding (BPE) corpus dictionary of word occurrences and initial tokenization rules](../sources/exam-papers/assets/da5004_2025T1_Q2_NA/ctx-130-136-passage-01-p008.png)



**Question ID:** `6406531172712`

**Type:** SA · **Marks:** 3
**PDF pages:** 9


Which pair will be merged in the third merge? Say the pair is (‘ab’,‘c’), then enter “abc” (without
quotes and white spaces). If there is a tie between two or more candidates, pick the one that
occurs first in the original vocabulary.

NOTE: Enter the exact answer without any extra space in the beginning or at the end.

**Source-marked answer (unverified key):**

````text
ough
````

**Source evidence:** [{"page": 9, "bbox": [22.87, 727.47, 54.78, 745.83], "type": "explicit field", "detail": "Possible Answers: ough"}]

#### Worked answer

**Answer:** ough

**Reasoning:** After ug and ugh, o+ugh occurs in drought×4 and tough×5: count 9; third merge is ough.

**Status:** `derived`.

---

---

<a id="da5004_2025T1_Q2_NA--q136"></a>

### 16. 2025 T1 Quiz 2 NA, Q136

**Topic:** Byte-pair encoding · **Routing rationale:** Tokenization and vocabulary: Assuming that the algorithm was stopped after 4 merges only, how will the word “trought&lt;/w&gt;” be tokenized with this vocabulary? Please note that &lt;/w&gt; is already

**Source:** [original extracted question](../sources/exam-papers/da5004_2025T1_Q2_NA.md#q136) · Record `da5004_2025T1_Q2_NA--q136`

#### Shared passage

**Question ID:** `6406531172695`

**Type:** General Note
**PDF pages:** 1, 2

General Note:

• If you find the given information is insufficient in any of the Numerical Answer Type (NAT) questions, enter -1 as the answer.
• In all your calculations, take at least two digits. For example, if the intermediate result is 1.860875, then take it as 1.86 to the next step.

![Question 118 General Note calculation instructions and NAT insufficiency guidelines](../sources/exam-papers/assets/da5004_2025T1_Q2_NA/q118-ctx-118-stem-01-p002.png)



#### Shared passage

**Question ID:** `6406531172707`

**Type:** Comprehension
**PDF pages:** 7, 8


Consider the following dictionary with the number of word occurrences in a corpus:

```python
wo = {
    "taught": 2,
    "laughter": 1,
    "drought": 4,
    "tough": 5
}
```

Note: Append `</w>` to each word at the end. You will have to do BPE merges on this dictionary to answer the following questions.

![Byte Pair Encoding (BPE) corpus dictionary of word occurrences and initial tokenization rules](../sources/exam-papers/assets/da5004_2025T1_Q2_NA/ctx-130-136-passage-01-p008.png)



**Question ID:** `6406531172714`

**Type:** MCQ · **Marks:** 3
**PDF pages:** 10


Assuming that the algorithm was stopped after 4 merges only, how will the word “trought&lt;/w&gt;” be tokenized with this vocabulary? Please note that &lt;/w&gt; is already appended to the word.

![Question 136 prompt: tokenization of word trought&lt;/w&gt; after 4 merges](../sources/exam-papers/assets/da5004_2025T1_Q2_NA/q136-q136-stem-01-p010.png)


**Options**

**A.**

t, r, ough, t&lt;/w&gt;

*Source option ID:* `6406533952728`

*Label added for presentation.*

**B.**

tr, ough, t&lt;/w&gt;

*Source option ID:* `6406533952729`

*Label added for presentation.*

**C.**

t, r, ou, gh, t&lt;/w&gt;

*Source option ID:* `6406533952730`

*Label added for presentation.*

**D.**

t, r, ough, t, &lt;/w&gt;

*Source option ID:* `6406533952731`

*Label added for presentation.*

**E.**

tr, ough, t, &lt;/w&gt;

*Source option ID:* `6406533952732`

*Label added for presentation.*

**F.**

None of these

*Source option ID:* `6406533952733`

*Label added for presentation.*

**Source-marked answer (unverified key):**

````text
t, r, ough, t</w>
````

**Source evidence:** [{"page": 10, "bbox": [23.62, 380.63, 119.02, 396.95], "type": "green source option", "detail": "Green marked option 6406533952728 (A)"}]

#### Worked answer

**Answer:** t, r, ough, t&lt;/w&gt;

**Reasoning:** After merges ug,ugh,ough,t&lt;/w&gt;, trought&lt;/w&gt; segments as [t,r,ough,t&lt;/w&gt;].

**Status:** `derived`.

---

---

<a id="da5004_2026T2_Q2_NA--q6"></a>

### 17. 2026 T2 Quiz 2 NA, Q6

**Topic:** Byte-pair encoding · **Routing rationale:** Tokenization and vocabulary: Which of the following options correctly reflect the internal state updates performed during a Byte Pair Encoding (BPE) training iteration?

**Source:** [original extracted question](../sources/exam-papers/da5004_2026T2_Q2_NA.md#q6) · Record `da5004_2026T2_Q2_NA--q6`

**Question ID:** `6406532197550`

**Type:** Multiple Select Question · **Marks:** 3
**PDF pages:** 4

Which of the following options correctly reflect the internal state updates performed during a Byte Pair Encoding (BPE) training iteration?

**Options**

**A.**

After a pair is chosen for merging, it is permanently added to the active
vocabulary list.

*Source option ID:* `6406537135102`

**B.**

The algorithm recalculates the log probability of the entire corpus before the
next iteration.

*Source option ID:* `6406537135103`

**C.**

The independent frequencies of the two constituent tokens that were part of
the merge are reduced by the frequency of the merged token.

*Source option ID:* `6406537135104`

**D.**

The original constituent tokens of the merged pair are removed from the
vocabulary to optimize dictionary size.

*Source option ID:* `6406537135105`

**Source-marked answer (unverified key):**

````text
A, C
````

**Source evidence:** [{"page": 4, "bbox": [23.6200008392334, 607.6840209960938, 119.01998901367188, 624.0040283203125], "type": "green source option", "detail": "Source option 6406537135102 rendered in green font indicating correct option"}, {"page": 4, "bbox": [23.6200008392334, 681.9640502929688, 119.01998901367188, 698.2840576171875], "type": "green source option", "detail": "Source option 6406537135104 rendered in green font indicating correct option"}]

#### Worked answer

**Answer:** A, C

**Reasoning:** After merging, add the concatenated symbol and reduce the component-symbol frequencies by the count of replaced occurrences; keep the original components available for other contexts.

**Status:** `derived`.

---

---

<a id="da5004_2025T3_Q2_NA--q107"></a>

### 18. 2025 T3 Quiz 2 NA, Q107

**Topic:** WordPiece association scores · **Routing rationale:** Tokenization and vocabulary: What is the score generated for the pair `['p', 'a']` before the first merge? ![Question 107 prompt: score generated for pair ['p', 'a'] before first merge](ass

**Source:** [original extracted question](../sources/exam-papers/da5004_2025T3_Q2_NA.md#q107) · Record `da5004_2025T3_Q2_NA--q107`

#### Shared passage

**Question ID:** `6406531815698`

**Portal container ID:** `6406531815698`

**Type:** Comprehension
**PDF pages:** 2

A corpus containing the following five words is tokenized using WordPiece algorithm:

| Word | Frequency |
| :--- | :--- |
| `play <w>` | 3 |
| `played <w>` | 2 |
| `pray <w>` | 1 |
| `prey <w>` | 5 |
| `reply <w>` | 4 |
| **Total** | **15** |

*Table 1: Word frequencies in the corpus before any merges*

The initial character-level vocabulary is:
$V_0 = \{\text{'p'}, \text{'l'}, \text{'r'}, \text{'a'}, \text{'y'}, \text{'d'}, \text{'e'}, \text{<w>}\}$.

Based on the above data, answer the given subquestions.

![WordPiece algorithm corpus word frequencies table and initial character vocabulary](../sources/exam-papers/assets/da5004_2025T3_Q2_NA/ctx-107-109-passage-01-p002.png)


**Scan-verified context correction:** The scan's initial vocabulary is V0 = {p, r, l, a, y, e, d, i, n, g, &lt;w&gt;}; the extracted passage omitted i, n and g.

**Question ID:** `6406531815699`

**Type:** SA · **Marks:** 2
**PDF pages:** 3


What is the score generated for the pair `['p', 'a']` before the first merge?

![Question 107 prompt: score generated for pair ['p', 'a'] before first merge](../sources/exam-papers/assets/da5004_2025T3_Q2_NA/q107-q107-stem-01-p003.png)


**Source-marked answer (unverified key):**

````text
0
````

**Source evidence:** [{"page": 3, "bbox": [22.9, 219.0, 132.2, 235.3], "type": "numeric-answer", "detail": "Possible Answers : 0"}]

> Editorial correction: The scan's initial vocabulary is V0 = {p, r, l, a, y, e, d, i, n, g, &lt;w&gt;}; the extracted passage omitted i, n and g. Evidence: assets/da5004_2025T3_Q2_NA/ctx-107-109-passage-01-p002.png

#### Worked answer

**Answer:** 0

**Reasoning:** No adjacent p,a occurs in the source corpus, so joint count is zero and WordPiece score is zero.

**Status:** `derived`.

---

---

<a id="da5004_2025T3_Q2_NA--q108"></a>

### 19. 2025 T3 Quiz 2 NA, Q108

**Topic:** WordPiece association scores · **Routing rationale:** Tokenization and vocabulary: What will be the score generated for the pair `['p', 'l']` before the first merge? ![Question 108 prompt: score generated for pair ['p', 'l'] before first merge

**Source:** [original extracted question](../sources/exam-papers/da5004_2025T3_Q2_NA.md#q108) · Record `da5004_2025T3_Q2_NA--q108`

#### Shared passage

**Question ID:** `6406531815698`

**Portal container ID:** `6406531815698`

**Type:** Comprehension
**PDF pages:** 2

A corpus containing the following five words is tokenized using WordPiece algorithm:

| Word | Frequency |
| :--- | :--- |
| `play <w>` | 3 |
| `played <w>` | 2 |
| `pray <w>` | 1 |
| `prey <w>` | 5 |
| `reply <w>` | 4 |
| **Total** | **15** |

*Table 1: Word frequencies in the corpus before any merges*

The initial character-level vocabulary is:
$V_0 = \{\text{'p'}, \text{'l'}, \text{'r'}, \text{'a'}, \text{'y'}, \text{'d'}, \text{'e'}, \text{<w>}\}$.

Based on the above data, answer the given subquestions.

![WordPiece algorithm corpus word frequencies table and initial character vocabulary](../sources/exam-papers/assets/da5004_2025T3_Q2_NA/ctx-107-109-passage-01-p002.png)


**Scan-verified context correction:** The scan's initial vocabulary is V0 = {p, r, l, a, y, e, d, i, n, g, &lt;w&gt;}; the extracted passage omitted i, n and g.

**Question ID:** `6406531815700`

**Type:** SA · **Marks:** 2
**PDF pages:** 3


What will be the score generated for the pair `['p', 'l']` before the first merge?

![Question 108 prompt: score generated for pair ['p', 'l'] before first merge](../sources/exam-papers/assets/da5004_2025T3_Q2_NA/q108-q108-stem-01-p003.png)


**Source-marked answer (unverified key):**

````text
0.06 to 0.07
````

**Source evidence:** [{"page": 3, "bbox": [22.9, 508.3, 132.2, 524.6], "type": "numeric-answer", "detail": "Possible Answers : 0.06 to 0.07"}]

> Editorial correction: The scan's initial vocabulary is V0 = {p, r, l, a, y, e, d, i, n, g, &lt;w&gt;}; the extracted passage omitted i, n and g. Evidence: assets/da5004_2025T3_Q2_NA/ctx-107-109-passage-01-p002.png

#### Worked answer

**Answer:** 0.06 to 0.07

**Reasoning:** pl count=9, p marginal=15, l marginal=9; score=9/(15·9)=1/15≈.0667.

**Status:** `derived`.

---

---

<a id="da5004_2025T3_Q2_NA--q109"></a>

### 20. 2025 T3 Quiz 2 NA, Q109

**Topic:** WordPiece association scores · **Routing rationale:** Tokenization and vocabulary: Which token will be generated in the first merge?

**Source:** [original extracted question](../sources/exam-papers/da5004_2025T3_Q2_NA.md#q109) · Record `da5004_2025T3_Q2_NA--q109`

#### Shared passage

**Question ID:** `6406531815698`

**Portal container ID:** `6406531815698`

**Type:** Comprehension
**PDF pages:** 2

A corpus containing the following five words is tokenized using WordPiece algorithm:

| Word | Frequency |
| :--- | :--- |
| `play <w>` | 3 |
| `played <w>` | 2 |
| `pray <w>` | 1 |
| `prey <w>` | 5 |
| `reply <w>` | 4 |
| **Total** | **15** |

*Table 1: Word frequencies in the corpus before any merges*

The initial character-level vocabulary is:
$V_0 = \{\text{'p'}, \text{'l'}, \text{'r'}, \text{'a'}, \text{'y'}, \text{'d'}, \text{'e'}, \text{<w>}\}$.

Based on the above data, answer the given subquestions.

![WordPiece algorithm corpus word frequencies table and initial character vocabulary](../sources/exam-papers/assets/da5004_2025T3_Q2_NA/ctx-107-109-passage-01-p002.png)


**Scan-verified context correction:** The scan's initial vocabulary is V0 = {p, r, l, a, y, e, d, i, n, g, &lt;w&gt;}; the extracted passage omitted i, n and g.

**Question ID:** `6406531815701`

**Type:** MCQ · **Marks:** 3
**PDF pages:** 3, 4


Which token will be generated in the first merge?

**Options**

**A.**

'pl'

![Option A: 'pl'](../sources/exam-papers/assets/da5004_2025T3_Q2_NA/q109-q109-option-a-01-p003.png)


*Source option ID:* `6406535903010`

**B.**

'la'

![Option B: 'la'](../sources/exam-papers/assets/da5004_2025T3_Q2_NA/q109-q109-option-b-01-p003.png)


*Source option ID:* `6406535903011`

**C.**

'ay'

![Option C: 'ay'](../sources/exam-papers/assets/da5004_2025T3_Q2_NA/q109-q109-option-c-01-p003.png)


*Source option ID:* `6406535903012`

**D.**

're'

![Option D: 're'](../sources/exam-papers/assets/da5004_2025T3_Q2_NA/q109-q109-option-d-01-p004.png)


*Source option ID:* `6406535903013`

**Source-marked answer (unverified key):**

````text
'la'
````

**Source evidence:** [{"page": 3, "bbox": [23.62, 731.87, 131.02, 748.37], "type": "marked-options", "detail": "Green checkmark option 6406535903011"}]

> Editorial correction: The scan's initial vocabulary is V0 = {p, r, l, a, y, e, d, i, n, g, &lt;w&gt;}; the extracted passage omitted i, n and g. Evidence: assets/da5004_2025T3_Q2_NA/ctx-107-109-passage-01-p002.png

#### Worked answer

**Answer:** 'la'

**Reasoning:** la joint count=5, l marginal=9, a marginal=6; score=5/54≈.0926, the highest candidate, so merge la.

**Status:** `derived`.

---

---

<a id="da5004_2025T3_Q2_NA--q125"></a>

### 21. 2025 T3 Quiz 2 NA, Q125

**Topic:** WordPiece association scores · **Routing rationale:** Tokenization and vocabulary: A WordPiece vocabulary contains `['play']`, `['##er']`, `['player']` and `['##s']`. How will the word 'players' be tokenized?

**Source:** [original extracted question](../sources/exam-papers/da5004_2025T3_Q2_NA.md#q125) · Record `da5004_2025T3_Q2_NA--q125`

**Question ID:** `6406531815717`

**Type:** MCQ · **Marks:** 2
**PDF pages:** 12

A WordPiece vocabulary contains `['play']`, `['##er']`, `['player']` and `['##s']`. How will the word 'players' be tokenized?

![Question 125 WordPiece vocabulary and tokenization of players](../sources/exam-papers/assets/da5004_2025T3_Q2_NA/q125-q125-stem-01-p012.png)


**Options**

**A.**

['play', '##er', '##s']

![Option A: ['play', '##er', '##s']](../sources/exam-papers/assets/da5004_2025T3_Q2_NA/q125-q125-option-a-01-p012.png)


*Source option ID:* `6406535903064`

**B.**

['player', '##s']

![Option B: ['player', '##s']](../sources/exam-papers/assets/da5004_2025T3_Q2_NA/q125-q125-option-b-01-p012.png)


*Source option ID:* `6406535903065`

**C.**

['players']

![Option C: ['players']](../sources/exam-papers/assets/da5004_2025T3_Q2_NA/q125-q125-option-c-01-p012.png)


*Source option ID:* `6406535903066`

**D.**

['p', 'l', 'a', 'y', '##s']

![Option D: ['p', 'l', 'a', 'y', '##s']](../sources/exam-papers/assets/da5004_2025T3_Q2_NA/q125-q125-option-d-01-p012.png)


*Source option ID:* `6406535903067`

**Source-marked answer (unverified key):**

````text
['player', '##s']
````

**Source evidence:** [{"page": 12, "bbox": [23.62, 616.78, 131.02, 633.1], "type": "marked-options", "detail": "Green checkmark option 6406535903065"}]

#### Worked answer

**Answer:** ['player', '##s']

**Reasoning:** The whole piece player is in the vocabulary, followed by continuation piece ##s. Therefore players → [player, ##s]; ##er is only needed if the prefix player were unavailable.

**Status:** `derived`.

---

---

<a id="da5004_2025T2_Q2_NA--q274"></a>

### 22. 2025 T2 Quiz 2 NA, Q274

**Topic:** Unigram language models and SentencePiece · **Routing rationale:** Tokenization and vocabulary: Given the input string: peanutbutter And the following vocabulary of subword tokens with their corresponding log-probabilities: | Subword | Log-Probability (bas

**Source:** [original extracted question](../sources/exam-papers/da5004_2025T2_Q2_NA.md#q274) · Record `da5004_2025T2_Q2_NA--q274`

**Question ID:** `6406531326574`

**Type:** MCQ · **Marks:** 3
**PDF pages:** 3, 4

Given the input string:
peanutbutter

And the following vocabulary of subword tokens with their corresponding log-probabilities:

| Subword | Log-Probability (base $e$) |
|---|---|
| pea | -1.0 |
| nut | -0.8 |
| but | -1.2 |
| ter | -0.7 |
| butter | -1.0 |
| peanut | -0.5 |
| t | -2.0 |
| er | -1.5 |

Using the Viterbi algorithm (as used in the SentencePiece tokenizer), determine the most probable tokenization of the input string. The probability of a tokenized sequence is the sum of the log-probabilities of the selected subwords. Only subwords from the vocabulary may be used.

![Viterbi algorithm tokenization problem with input string peanutbutter and vocabulary table](../sources/exam-papers/assets/da5004_2025T2_Q2_NA/q274-q274-stem-01-p004.png)


**Options**

**A.**

[peanut, but, ter]

![Option A: [peanut, but, ter]](../sources/exam-papers/assets/da5004_2025T2_Q2_NA/q274-q274-option-a-01-p004.png)


*Source option ID:* `6406534441559`

**B.**

[pea, nut, butter]

![Option B: [pea, nut, butter]](../sources/exam-papers/assets/da5004_2025T2_Q2_NA/q274-q274-option-b-01-p004.png)


*Source option ID:* `6406534441560`

**C.**

[peanut, butter]

![Option C: [peanut, butter]](../sources/exam-papers/assets/da5004_2025T2_Q2_NA/q274-q274-option-c-01-p004.png)


*Source option ID:* `6406534441561`

**D.**

[pea, nut, but, ter]

![Option D: [pea, nut, but, ter]](../sources/exam-papers/assets/da5004_2025T2_Q2_NA/q274-q274-option-d-01-p004.png)


*Source option ID:* `6406534441562`

**Source-marked answer (unverified key):**

````text
[peanut, butter]
````

**Source evidence:** [{"page": 4, "bbox": [23.62, 471.4, 131.02, 487.72], "type": "marked-options", "detail": "Green checkmark option 6406534441561"}]

#### Worked answer

**Answer:** [peanut, butter]

**Reasoning:** [peanut,butter]=−.5−1.0=−1.5; [peanut,but,ter]=−2.4; [pea,nut,butter]=−2.8. Maximum log score −1.5 wins.

**Status:** `derived`.

---

---

<a id="da5004_2025T3_Q2_NA--q126"></a>

### 23. 2025 T3 Quiz 2 NA, Q126

**Topic:** Unigram language models and SentencePiece · **Routing rationale:** Tokenization and vocabulary: How does SentencePiece handle whitespace characters (like spaces) during tokenization?

**Source:** [original extracted question](../sources/exam-papers/da5004_2025T3_Q2_NA.md#q126) · Record `da5004_2025T3_Q2_NA--q126`

**Question ID:** `6406531815718`

**Type:** MCQ · **Marks:** 2
**PDF pages:** 13

How does SentencePiece handle whitespace characters (like spaces) during tokenization?

**Options**

**A.**

It only keeps whitespace that appears next to punctuation marks.

*Source option ID:* `6406535903068`

**B.**

It discards all whitespace as a pre-processing step.

*Source option ID:* `6406535903069`

**C.**

It replaces all whitespace with a special [SPACE] token.

*Source option ID:* `6406535903070`

**D.**

It treats whitespace as part of the text stream and encodes it, often using a symbol like   (underscore).

*Source option ID:* `6406535903071`

**Source-marked answer (unverified key):**

````text
It treats whitespace as part of the text stream and encodes it, often using a symbol like   (underscore).
````

**Source evidence:** [{"page": 13, "bbox": [23.62, 176.56, 131.02, 192.88], "type": "marked-options", "detail": "Green checkmark option 6406535903071"}]

#### Worked answer

**Answer:** It treats whitespace as part of the text stream and encodes it, often using a symbol like (underscore).

**Reasoning:** SentencePiece preserves spaces as part of the stream by mapping whitespace to a visible meta-symbol (often ▁), so it need not use external whitespace pre-tokenization.

**Status:** `derived`.

---

---

<a id="da5004_2026T2_Q2_NA--q19"></a>

### 24. 2026 T2 Quiz 2 NA, Q19

**Topic:** Unigram language models and SentencePiece · **Routing rationale:** Tokenization and vocabulary: Using a unigram language model, identify the segment with the highest probability from the given options:

**Source:** [original extracted question](../sources/exam-papers/da5004_2026T2_Q2_NA.md#q19) · Record `da5004_2026T2_Q2_NA--q19`

#### Shared passage

**Question ID:** `6406532197552`

**Type:** Comprehension
**PDF pages:** 8, 9

Consider the following corpus consisting of 4 words (ignore spaces and punctuation).

```text
there is no spoon
```

The vocabulary is constructed using the whole words in this corpus and the individual characters in this corpus. The vocabulary should now have 13 tokens. Use this vocabulary for the given subquestions.

**Question ID:** `6406532197554`

**Type:** Multiple Choice Question · **Marks:** 3
**PDF pages:** 9


Using a unigram language model, identify the segment with the highest probability from the given options:

**Options**

**A.**

n, o, i, s, e, s

*Source option ID:* `6406537135115`

**B.**

no, is, e, s

*Source option ID:* `6406537135116`

**C.**

nois, e, s

*Source option ID:* `6406537135117`

**D.**

no, i, s, e, s

*Source option ID:* `6406537135118`

**Source-marked answer (unverified key):**

````text
B
````

**Source evidence:** [{"page": 9, "bbox": [23.6200008392334, 461.8639831542969, 119.01998901367188, 478.1839904785156], "type": "green source option", "detail": "Source option 6406537135116 rendered in green font indicating correct option"}]

#### Worked answer

**Answer:** B

**Reasoning:** Using the corpus token counts over 18 total token occurrences: p(no)=1/18,p(is)=1/18,p(e)=2/18,p(s)=2/18, so path B has product 4/18^4. Path D is 8/18^5, only 1/9 as large; A is 32/18^6, smaller still. C contains unavailable piece nois.

**Status:** `derived`.

---

---
