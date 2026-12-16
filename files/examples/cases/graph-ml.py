"""Prevent the reverse-edge leak

An undirected connection may appear twice in a storage table. Removing only one direction leaves a training feature that identifies the held-out answer. Canonicalize an undirected pair before splitting, then regenerate neighbor lists exclusively from the allowed edges.

Only the B–C connection survives, represented in both directions. For truly directed data, reversing a connection changes its meaning. In that case do not sort the pair automatically. Define whether the reverse relation is available at inference and make the split reflect that decision.
"""

edges = [("A", "B"), ("B", "A"), ("B", "C"), ("C", "B")]
held = {("A", "B")}


def edge_id(a, b):
    return tuple(sorted((a, b)))


train = [(a, b) for a, b in edges if edge_id(a, b) not in held]
print(train)
assert set(train) == {("B", "C"), ("C", "B")}
