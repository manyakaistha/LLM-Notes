"""Deterministic teaching calculations; no model training or measured benchmark."""
from collections import Counter
import hashlib
import re

NC, DC, AN, AD = 8.8e13, 5.4e13, 0.076, 0.095


def loss(n, d):
    return ((NC / n) ** (AN / AD) + DC / d) ** AD


def normalize(text):
    return " ".join(text.casefold().split())


def shingles(text, k=3):
    words = re.findall(r"\w+", normalize(text))
    return {tuple(words[i:i+k]) for i in range(len(words)-k+1)}


def jaccard(a, b):
    return len(a & b) / len(a | b) if a | b else 1.0


if __name__ == "__main__":
    for d in (1e7, 1e8):
        print(f"Kaplan prediction N=100000000 D={int(d)} loss={loss(1e8,d):.6f} nats/token")
    n, d = 7e9, 140e9
    print(f"Dense compute estimate 6ND={6*n*d:.3e} FLOPs")
    weights = {"web": 0.5, "books": 0.3, "code": 0.2}
    sizes = {"web": 1000, "books": 100, "code": 200}
    budget = 1000
    for name, weight in weights.items():
        exposure = budget * weight
        print(f"{name}: sampled_tokens={exposure:.0f} effective_epochs={exposure/sizes[name]:.2f}")
    docs = ["The small model learns from clean data.",
            "The small model learns from clean data.",
            "The small model learns from clean text.",
            "Contact alice@example.org for details."]
    unique = list(dict.fromkeys(docs))
    hashes = {hashlib.sha256(normalize(x).encode()).hexdigest() for x in docs}
    print(f"Exact dedup: input={len(docs)} retained={len(unique)} normalized_hashes={len(hashes)}")
    similarity = jaccard(shingles(docs[0]), shingles(docs[2]))
    print(f"Three-word shingle Jaccard(doc1,doc3)={similarity:.6f}")
    redacted = re.sub(r"[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}", "[EMAIL]", docs[3])
    print(f"PII teaching example: {redacted}")
    gram_counts = Counter(tuple(re.findall(r"\w+", x.casefold())) for x in docs)
    assert sum(gram_counts.values()) == 4
    assert loss(1e8, 1e8) < loss(1e8, 1e7)
    assert len(unique) == 3 and abs(similarity - 2/3) < 1e-12
