"""Detect an abrupt change after the reference frame

Suppose the source contains a static lamp. Track its horizontal coordinate in the original image and in the first four generated frames. Compare the first displacement with the ordinary inter-frame displacements. This catches a jump that a smoothness calculation on generated frames alone misses.

The twenty-pixel boundary jump dominates the one-pixel movement in the clip. Verify that both tracks use the same crop and scale before blaming the generator. For intended camera movement track a stationary background landmark too.
"""

from statistics import median

track = [50, 70, 71, 72, 73]
steps = [abs(b - a) for a, b in zip(track, track[1:])]
boundary = steps[0]
typical = median(steps[1:])
print(boundary, typical)
assert boundary > 5 * typical
