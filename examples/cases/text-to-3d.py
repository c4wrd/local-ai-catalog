"""Check scale and axis conventions after exporting

A text generator may normalize a mesh into a unit box. Inspect the bounding extents before applying an assumed scale. In this fixture the intended object is taller than it is wide. Its y axis is vertical and its height should become 1.8 metres.

The required factor is 0.9 metres per source unit. The restored width is 0.9 metres. If another program expects z as its vertical axis, rotate the coordinate frame explicitly and verify handedness and normals. Uniform scaling alone cannot repair reversed axes.
"""

points = [(-0.5, 0, -0.25), (0.5, 2, 0.25), (0.3, 1, -0.2)]
extent = [max(axis) - min(axis) for axis in zip(*points)]
factor = 1.8 / extent[1]
print([round(v * factor, 3) for v in extent])
assert extent == [1, 2, 0.5]
