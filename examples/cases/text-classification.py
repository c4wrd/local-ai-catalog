"""Measure confidence calibration by bin

Use the maximum predicted probability and whether the selected label was correct. Within each confidence band compare the average probability with empirical accuracy. Weight the absolute gaps by the fraction of examples in each band.

The high-confidence bin predicts 0.9 while achieving 0.5 accuracy. The lower bin predicts 0.6 and achieves 0.5. With equal bin sizes the expected calibration error is 0.25. Four cases are enough to check arithmetic only. Larger runs need counts per bin and a documented binning convention.
"""

data = [(0.9, 1), (0.9, 0), (0.6, 1), (0.6, 0)]
gap = 0
for lo, hi in [(0, 0.8), (0.8, 1.01)]:
    group = [(p, ok) for p, ok in data if lo <= p < hi]
    if group:
        gap += abs(sum(p - ok for p, ok in group)) / len(data)
print(round(gap, 3))
assert round(gap, 3) == 0.25
