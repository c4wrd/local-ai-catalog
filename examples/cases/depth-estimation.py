"""Calibrate scale on separate scenes

Suppose a camera consistently predicts depths twice the measured distance. Use a median of calibration ratios to suppress one faulty reading. Then lock the scale before scoring a held-out scene. This procedure assumes multiplicative scale ambiguity and positive values in both arrays.

The median selects 0.5 despite the outlier. The last test point remains 10% too far, giving 5% mean relative error. A relative inverse-depth output may need inversion or affine alignment instead. Never assume a scale learned on one camera transfers to a new lens or crop.
"""

from statistics import median

calibration = [(2, 1), (6, 3), (10, 9)]
factor = median(true / pred for pred, true in calibration)
test = [(8, 4), (11, 5)]
errors = [abs(pred * factor - true) / true for pred, true in test]
print(factor, sum(errors) / len(errors))
assert factor == 0.5 and max(errors) == 0.1
