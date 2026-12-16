"""Implement nucleus selection and examine the cutoff

Start from probabilities after temperature scaling and normalization. Sort candidates in descending order. Include the token that makes the running sum reach the requested mass, then renormalize only the retained probabilities.

At p=0.8 the first two tokens survive. Lowering p to 0.5 leaves only the first candidate, so sampling behaves deterministically for this specific distribution. With flatter scores the same setting can retain several alternatives. Stable sorting matters for tied scores.
"""


def nucleus(probs, p):
    if not 0 < p <= 1:
        raise ValueError("p outside (0,1]")
    keep = {}
    total = 0
    for token, weight in sorted(probs.items(), key=lambda kv: -kv[1]):
        keep[token] = weight
        total += weight
        if total >= p:
            break
    return {k: v / total for k, v in keep.items()}


dist = {"blue": 0.6, "green": 0.25, "red": 0.1, "grey": 0.05}
print(nucleus(dist, 0.8))
assert list(nucleus(dist, 0.8)) == ["blue", "green"]
