"""Avoid rapid switching near a threshold

Use one threshold to enter a speech segment and a lower one to leave it. Scores in between keep the current state. This hysteresis avoids repeated on and off decisions when confidence hovers near the boundary.

The two frames following onset remain active despite dropping below the onset threshold. At 20 ms per frame the four active frames represent 80 ms. For a real detector test whether brief quiet gaps between syllables should be merged and account for any added lookahead latency.
"""

scores = [0.2, 0.8, 0.55, 0.49, 0.35, 0.2, 0.6, 0.85]
active = False
flags = []
for p in scores:
    active = p >= 0.4 if active else p >= 0.7
    flags.append(int(active))
print(flags, sum(flags) * 20, "ms")
assert flags == [0, 1, 1, 1, 0, 0, 0, 1]
