"""Mirror landmarks and restore left-right identity

Image columns are numbered from zero. Under horizontal reflection, the last column maps to the first. This example also swaps the labels of paired landmarks, as an augmentation pipeline might do when expressing the reflected subject under the original convention.

One reflection moves the points to x=29 and x=89 and swaps the y values. Two reflections restore the original pose. A round-trip alone cannot detect two identical label errors, so the exercise checks the single-step expected result as well.
"""

width = 100
pose = {"left": (10, 20), "right": (70, 23)}


def mirror(points):
    return {
        new: (width - 1 - points[old][0], points[old][1])
        for new, old in [("left", "right"), ("right", "left")]
    }


flipped = mirror(pose)
print(flipped)
assert flipped == {"left": (29, 23), "right": (89, 20)}
assert mirror(flipped) == pose
