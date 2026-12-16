"""Measure the first relevant result over a fixed cutoff

For each question the search system returns three document IDs. The reviewer supplies a set of acceptable IDs. Compute the reciprocal of the first relevant rank and assign zero if none appear. Include misses in the denominator.

The first question scores 1, the second 0.5 and the last 0, giving a mean of 0.5. Add the missing relevant document in fourth position. The metric at three should stay unchanged. If a user routinely needs several sources, add a coverage metric as well.
"""


def rr(ranked, relevant, k=3):
    return next((1 / i for i, x in enumerate(ranked[:k], 1) if x in relevant), 0)


results = [
    rr(["a", "b", "c"], {"a", "c"}),
    rr(["a", "b", "c"], {"b"}),
    rr(["c", "b", "a", "d"], {"d"}),
]
print(results, sum(results) / len(results))
assert sum(results) / len(results) == 0.5
