"""Measure the effect of a center crop

A preprocessing chain scales the short side to 256 pixels and takes a central 224-square crop. Work out the retained rectangle in original coordinates. An object can disappear completely before the first neural layer even though the original image contains a clear label.

The crop spans x from 420 to 1260 in this wide image. A subject centered at x=150 disappears. Compare whole-frame resize with padding, or take several deterministic crops and combine predictions. Keep the original processor as the reference and remeasure accuracy when changing the input geometry.
"""

width, height = 1680, 960
scale = 256 / min(width, height)
half = 112 / scale
left, right = width / 2 - half, width / 2 + half
print(left, right, left <= 150 < right)
assert (left, right) == (420, 1260)
