"""Measure sampling coverage before classifier accuracy

Consider a 60-frame clip where frames 20 through 25 contain a short event. Sample every fifteenth frame and test all possible phase offsets. The calculation estimates the best achievable event visibility under this sampler if the rest of the clip contains no clues.

Only six of fifteen offsets include an event frame. A perfect frame detector could still miss the event in 60% of uniformly phased trials. Decrease the stride or evaluate multiple offsets and report the additional decoding cost.
"""

event = set(range(20, 26))
stride = 15
offsets = [o for o in range(stride) if event.intersection(range(o, 60, stride))]
print(offsets, len(offsets) / stride)
assert len(offsets) == 6
