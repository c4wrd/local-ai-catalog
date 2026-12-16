"""Choose the correct signal range for PSNR

Peak signal-to-noise ratio compares squared error to the maximum representable signal. A normalized tensor has a different peak from an 8-bit image. The score should be unchanged when both images and the peak are scaled consistently.

Both calculations produce approximately 28.13 dB. Passing 255 as the peak for data already divided by 255 would inflate the score by about 48.13 dB. Record the pixel range, color space and whether borders were cropped with every restoration result.
"""

from math import log10, isclose


def psnr(a, b, peak):
    mse = sum((x - y) ** 2 for x, y in zip(a, b, strict=True)) / len(a)
    return 10 * log10(peak**2 / mse) if mse else float("inf")


a, b = [0, 100], [10, 90]
p = psnr(a, b, 255)
q = psnr([v / 255 for v in a], [v / 255 for v in b], 1)
print(round(p, 2), round(q, 2))
assert isclose(p, q)
