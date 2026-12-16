"""Distinguish a moving subject from a camera pan

Track one subject and a landmark that should remain fixed in the world. Subtract the landmark displacement from the subject displacement. This removes a shared horizontal translation under a simple camera model.

The first clip appears to move 30 pixels but has no relative motion. The second has 25 pixels of subject motion after compensation. For rotation, parallax or zoom a single landmark is inadequate. Estimate a transform from several landmarks and evaluate residuals away from the fitted points.
"""


def displacement(subject, landmark):
    return (subject[-1] - subject[0]) - (landmark[-1] - landmark[0])


pan = displacement([10, 25, 40], [40, 55, 70])
move = displacement([10, 25, 40], [40, 42, 45])
print(pan, move)
assert (pan, move) == (0, 25)
