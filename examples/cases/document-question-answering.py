"""Check coordinate conversion using a known word

OCR tools often return top-left pixel coordinates. Some layout encoders expect integers normalized between zero and 1,000. This example uses an upright 800 by 1,200 page. Transform x and y with different denominators and check the inverse transform before tokenizing.

The normalized rectangle should be [100, 200, 300, 250]. A one-pixel tolerance can absorb rounding at this resolution. If OCR operates on a rotated or cropped image, first map its coordinates back to the page used by the model. Test corners and a central box to distinguish translation from scale.
"""

box = (80, 240, 240, 300)
dims = (800, 1200, 800, 1200)
normalized = [round(1000 * v / d) for v, d in zip(box, dims)]
restored = [round(v * d / 1000) for v, d in zip(normalized, dims)]
print(normalized, restored)
assert tuple(restored) == box
