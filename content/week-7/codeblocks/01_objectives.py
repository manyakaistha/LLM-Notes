import math

tokens = ['The', 'small', 'cat', 'sat', 'on', 'the', 'mat', '.']
spans = [(1, 3), (5, 7)]
source, target, pos = [], [], 0
for index, (start, end) in enumerate(spans):
    sentinel = f'<extra_id_{index}>'
    source += tokens[pos:start] + [sentinel]
    target += [sentinel] + tokens[start:end]
    pos = end
source += tokens[pos:]
target += [f'<extra_id_{len(spans)}>']
print('T5 input:', ' '.join(source))
print('T5 target:', ' '.join(target))
print('BART target:', ' '.join(tokens))
sizes, cap, temperature = [100, 1000, 10000], 1000, 2
weights = [min(n, cap) for n in sizes]
probabilities = [w / sum(weights) for w in weights]
tempered = [p ** (1 / temperature) for p in probabilities]
print('Capped probabilities:', ', '.join(f'{p:.4f}' for p in probabilities))
print('Temperature-2 probabilities:', ', '.join(f'{p / sum(tempered):.4f}' for p in tempered))
print('Baseline token slots:', 128 * 512 * 2**19)
print('Fraction of 156B:', f'{100 * 128 * 512 * 2**19 / 156_000_000_000:.2f}%')
