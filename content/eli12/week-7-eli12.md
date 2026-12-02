---
title: "Week 7 in Plain Language"
week: 7
status: complete
date: 2026-12-02
prev: "[[week-5-eli12|Week 5]]"
next: "[[week-8-eli12|Week 8]]"
map: "[[Knowledge-Map]]"
tags: [llm/week-07, llm/eli12]
---

# Week 7 in plain language

See [Week 7: BART, GPT-2 and T5](../week-7/week-7-notes.md) for equations and [Week 7 Exam-Focused Notes](../week-7/week-7-exam-focused-notes.md) for revision.

Imagine three ways to practise with a book.

**GPT-2 continues the story.** Cover everything after the current word, then guess the next word from what came before. Repeat. At test time, a task description and an input can be placed in the visible text. The continuation may answer the task. This is zero-shot if no task examples are supplied and the model's weights are not changed. It may still answer incorrectly.

**BART repairs a damaged page.** An encoder reads the damaged page in both directions. A decoder writes the whole clean page from left to right, using the encoder's representation as a reference. Damage may delete words, hide spans or reorder sentences. This is a training exercise; missing information may have several plausible answers.

**T5 fills numbered holes.** Replace each group of missing words with a different marker. If the sentence is `The [0] sat on [1].`, and the missing words were `small cat` and `the mat`, the answer is `[0] small cat [1] the mat [2]`. The last marker ends the answer. The model predicts all missing groups in order, one token at a time. It does not reconstruct all visible words as BART does.

T5 also uses a label at the start of the input to name a task: `summarize:`, `translate English to German:`, or a classification task label. Its answer is text even when the answer represents a category or number. One shared format makes many tasks fit one interface; it does not promise all tasks are equally easy.

**Why do masks matter?** During a next-word test, a model must not look at the answer in advance. A causal mask blocks future positions. A prefix model can read the whole question first and then write the answer left to right. An encoder–decoder similarly reads the whole provided input, then generates an answer causally.

**Why cap big datasets?** Imagine choosing a game by drawing a ticket for every example in each game. A huge game would be picked almost every time. A cap limits its tickets; a higher sampling temperature then makes the chances more even. This controls how often tasks are practised, not the randomness of the model's word choices.

**What is an adapter?** It is a small trainable detour added to a much larger frozen network. It can learn a task using fewer updated weights, although information still has to pass through the large network. A larger detour costs more parameters.

**Check yourself.** If two neighboring words are missing in T5, how many markers replace that span? One. Does GPT-2 get a new set of weights when only the prompt changes? No. Does BART's decoder write just the missing words? No: its training target is the whole clean sequence.
