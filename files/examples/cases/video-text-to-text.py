"""Translate sampled indices back to source time

A reader receives four frames drawn from a variable-rate recording. Its answer points to positions within that shortlist. Use the recorded presentation timestamps to reconstruct the event interval. The shortlist index divided by the original frame rate is meaningless because most frames were skipped.

The opening and closing frames are 1.65 seconds apart. If the relevant transitions occur between sampled frames, the exact event duration is unknown. Report the bracketing intervals and request denser evidence for short events.
"""

timestamps = [0.0, 0.3, 0.62, 1.1, 1.8, 2.2, 2.75, 3.0]
sampled = [0, 3, 6, 7]
opened, closed = 1, 2
start, end = [timestamps[sampled[i]] for i in (opened, closed)]
print(start, end, round(end - start, 2))
assert round(end - start, 2) == 1.65
