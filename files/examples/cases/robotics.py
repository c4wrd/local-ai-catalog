"""Synchronize a recorded simulated episode

A simulated camera and a state logger emit observations at different intervals. Match each frame to the most recent earlier state rather than borrowing one from the future. Reject a match if it is too old. The timestamps here are in milliseconds.

The first two frames have valid states. The third exceeds the 50 ms tolerance. A closest-time rule could instead use a future state and make an offline prediction look unusually accurate. Check the two streams share the same clock origin before using this calculation.
"""

from bisect import bisect_right

states = [0, 50, 100, 150, 200]
frames = [40, 105, 265]


def match(t):
    j = bisect_right(states, t) - 1
    return states[j] if j >= 0 and t - states[j] <= 50 else None


aligned = [match(t) for t in frames]
print(aligned)
assert aligned == [0, 100, None]
