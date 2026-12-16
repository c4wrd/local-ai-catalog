"""Measure how much prompting a mask needs

A single quality number can hide a long sequence of corrective clicks. Record overlap after each prompt and ask how many interactions are needed to reach a target. Set a fixed budget and retain failures to prevent survivor bias.

Two of three examples reach 0.85 within three clicks. The observed mean of two clicks among successes excludes a failed object. Report that denominator. For an interactive tool also time each update, since a smaller number of slow clicks can still take longer overall.
"""

curves = [[0.91, 0.93, 0.94], [0.4, 0.81, 0.88], [0.2, 0.4, 0.65]]


def effort(curve, threshold=0.85):
    return next((i for i, q in enumerate(curve, 1) if q >= threshold), None)


counts = [effort(c) for c in curves]
print(counts, "successes", sum(n is not None for n in counts))
assert counts == [1, 3, None]
