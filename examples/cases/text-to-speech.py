"""Separate startup delay from synthesis speed

Measure elapsed wall time from request submission to first audio and from submission to completion. The duration of generated audio comes from sample count divided by sample rate. Compare two systems serving the same twelve-second utterance.

Both systems finish in three seconds and have the same real-time factor. The second spends 1.4 seconds longer before the first sound. In an interactive client also monitor the gaps between chunks. A fast initial packet followed by starvation is not continuous playback.
"""

samples, sample_rate = 288000, 24000
duration = samples / sample_rate
runs = [(0.2, 3), (1.6, 3)]
for first, complete in runs:
    print("first", first, "RTF", complete / duration)
assert duration == 12 and runs[0][1] / duration == 0.25
