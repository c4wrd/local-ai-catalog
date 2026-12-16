"""Exclude the query itself in a retrieval test

Each row identifies a physical object, viewpoint and a short illustrative descriptor. Compare the first view to the rest. Leaving the first row in the gallery can produce a perfect match unrelated to cross-view robustness.

The second mug image ranks first using these unit-length vectors. Replace its vector with a rotated feature and see whether the cup distractor wins. In real data group burst photographs by capture session before splitting, since near-identical frames can cause the same leakage as an exact duplicate.
"""

items = [
    ("mug", "front", (1, 0)),
    ("cup", "front", (0.6, 0.8)),
    ("mug", "side", (0.8, 0.6)),
]
query = items[0][2]


def similarity(item):
    return sum(a * b for a, b in zip(query, item[2]))


best = max(items[1:], key=similarity)
print(best[:2], similarity(best))
assert best[:2] == ("mug", "side")
