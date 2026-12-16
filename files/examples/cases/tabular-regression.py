"""Inspect bias within value bands

The residual is prediction minus truth. Positive residuals mean overestimation. A balanced set of positive and negative errors can average to zero while each price band is systematically wrong. Split by a predefined target boundary for diagnosis.

The smaller values are overestimated by ten units and larger values underestimated by ten. The aggregate bias is zero while every prediction has an absolute error of ten. Use these slices for diagnosis. Choosing a correction based on the true target at inference time would leak the answer.
"""

from statistics import mean

observations = [(20, 30), (30, 40), (80, 70), (100, 90)]
errors = [pred - true for true, pred in observations]
by_band = [
    mean(p - y for y, p in observations if (y >= 50) == high) for high in [False, True]
]
print(mean(errors), mean(map(abs, errors)), by_band)
assert mean(errors) == 0 and by_band == [10, -10]
