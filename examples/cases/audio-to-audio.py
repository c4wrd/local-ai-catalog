"""Align a delayed signal before measuring distortion

An enhancement pipeline can delay audio by a fixed number of samples. Subtracting the unaligned waveforms penalizes timing as though it were noise. Inject a known short pulse pattern, leave room for the tail and compare the complete reference at each plausible nonnegative delay.

Here a delay of two samples yields zero squared error. At 16 kHz each sample represents 0.0625 milliseconds. In production search only the documented latency range. Estimate a fixed delay on a calibration signal and report it alongside quality. Letting every clip choose an arbitrary shift can conceal timing defects.
"""

clean = [0, 1, -1, 0, 0.5, 0]
output = [0, 0] + clean + [0]


def error(delay):
    return sum((v - output[i + delay]) ** 2 for i, v in enumerate(clean))


delay = min(range(len(output) - len(clean) + 1), key=error)
print(delay, "samples", error(delay), "squared error")
assert delay == 2 and error(delay) == 0
