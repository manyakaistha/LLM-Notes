text = "bad"
logp = {"b": -3.0, "a": -2.0, "d": -3.0, "bad": -7.0}
paths = [("b", "a", "d"), ("bad",)]
for path in paths:
    score = sum(logp[piece] for piece in path)
    print(f"{path}: {score:.1f}")
winner = max(paths, key=lambda path: sum(logp[piece] for piece in path))
print("best:", winner)
