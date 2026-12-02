---
title: "Week 5: Tokenizers Explained Simply"
week: 5
status: complete
date: 2026-12-02
prev: "[[week-5-notes|Week 5 Notes]]"
map: "[[Knowledge-Map]]"
tags: [llm/week-05, llm/tokenization, llm/eli12]
---

# Week 5: Tokenizers Explained Simply

## The recipe analogy

A language model does its calculations on numbered pieces, not directly on words. A tokenizer is the recipe that cuts the text into those pieces and looks up each piece's number. If a piece has ID 17, the model uses row 17 of its embedding table. The cuts matter: changing them changes how many model steps a sentence takes and how much memory the vocabulary needs.

## Three ways to cut text

- **Characters:** use tiny pieces. The dictionary is small, but sentences become long.
- **Whole words:** use big pieces. Sentences are short, but a new word may not be in the dictionary.
- **Subwords:** reuse familiar chunks and combine them for unfamiliar words. This balances dictionary size and sentence length.

Imagine a box of letter tiles. If you have tiles for `play` and `ing`, you can build “playing” even if you never stored the whole word as one piece.

## Three subword strategies

**BPE** repeatedly joins the neighboring pair that appears most often in the training text. If a pair occurs in a word many times, those occurrences count many times. If two pairs tie, the rules need to say how the tie is broken. After learning, the tokenizer follows the saved merge order on new text; it does not count the new text to decide what to merge.

**WordPiece** also combines neighbors, but considers how surprising or informative their pairing is compared with how common each part already is. It can prefer a rarer but tightly associated pair over a more frequent pair made from very common pieces.

**Unigram LM** starts with many possible chunks and removes the less useful ones. It assigns probabilities to chunks. For a sentence, it compares possible ways of cutting it by adding the log probabilities. The best total wins. A single big chunk does not always win; it wins only if its probability makes that total larger.

SentencePiece is a tool that can run more than one of these strategies. It can also represent spaces as a symbol and process text without first asking a language-specific program to find word boundaries. That is helpful when combining languages with different writing conventions.

## Remember the trade-off

A bigger dictionary usually means fewer pieces per sentence, but the model needs a larger table of vectors for those pieces. A smaller dictionary saves table space but makes sentences longer. There is no magic dictionary size that is best for every model and language.

**One-line memory aid:** BPE counts pairs, WordPiece scores pairs, Unigram scores whole segmentations.

For exact equations, a worked trace, and source references, continue to [the full Week 5 notes](../week-5/week-5-notes.md).
