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
