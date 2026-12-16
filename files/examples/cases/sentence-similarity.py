"""Select a duplicate threshold by error cost

Suppose a knowledge base proposes merging similar questions. A false merge loses a distinction between policies and costs five units. Missing a duplicate costs only one unit of extra review. These validation pairs give a small illustration of a cost-sensitive threshold.

A threshold of 0.95 misses two genuine duplicates but avoids the expensive false merge at 0.91. If every proposed pair receives a human review first, the cost ratio may change. Choose the threshold on validation examples and assess a separate held-out set once.
"""

pairs = [(0.98, 1), (0.91, 0), (0.87, 1), (0.82, 1), (0.63, 0)]


def cost(t):
    return sum(
        5 if not truth else 1 for score, truth in pairs if (score >= t) != bool(truth)
    )


thresholds = [0.8, 0.85, 0.9, 0.95]
print([(t, cost(t)) for t in thresholds])
assert min(thresholds, key=cost) == 0.95
