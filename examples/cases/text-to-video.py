"""Check the direction and continuity of motion

A prompt asks for a ball moving smoothly to the right. The endpoint displacement alone can miss reversals. Calculate the fraction of positive steps and the largest single movement. Annotate missing detections explicitly rather than turning them into zeros.

Both tracks finish 20 pixels to the right. The second moves backward once and then jumps 13 pixels. Score only after compensating for camera movement. A changing object center due to occlusion can imitate a trajectory error.
"""


def motion(track):
    steps = [b - a for a, b in zip(track, track[1:])]
    return sum(steps), sum(x > 0 for x in steps) / len(steps), max(map(abs, steps))


a = motion([0, 5, 10, 15, 20])
b = motion([0, 4, 2, 15, 20])
print(a, b)
assert a[0] == b[0] and b[1] < 1 and b[2] > a[2]
