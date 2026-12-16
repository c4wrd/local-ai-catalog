"""Separate edit success from collateral change

This small grayscale example stands in for a brightness edit to a selected foreground. Decide whether the requested pixels became substantially brighter. Count large unintended changes outside the edit separately. A whole-image mean would blend the two objectives.

Both target pixels changed as requested but one of the four protected pixels also changed. Compare against an identity pass to estimate codec and autoencoder drift. An absolute difference of ten is meaningful only for this illustrative 8-bit scale. Normalize before transferring the threshold.
"""

source = [20, 25, 60, 60, 20, 20]
edited = [21, 25, 95, 99, 70, 21]
target = {2, 3}
delta = [b - a for a, b in zip(source, edited)]
success = sum(delta[i] >= 30 for i in target)
leaks = sum(abs(d) > 10 for i, d in enumerate(delta) if i not in target)
print(success, "target hits", leaks, "leaks")
assert success == 2 and leaks == 1
