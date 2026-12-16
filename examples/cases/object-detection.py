"""Compare containment with intersection over union

When one box sits inside another, the intersection can cover the smaller box completely while still occupying only a quarter of the union. This exercise uses continuous corner coordinates and requires positive-area boxes.

The nested box scores 0.25, while a second box touching only an edge scores zero. A prediction that detects a logo inside a truck may be well localized for the logo but is a poor truck detection. Use the same label taxonomy and coordinate convention for reference and prediction.
"""


def area(box):
    x, y, u, v = box
    return max(0, u - x) * max(0, v - y)


def iou(a, b):
    intersect = area(
        (max(a[0], b[0]), max(a[1], b[1]), min(a[2], b[2]), min(a[3], b[3]))
    )
    return intersect / (area(a) + area(b) - intersect)


outer = (0, 0, 10, 10)
print(iou(outer, (0, 0, 5, 5)), iou(outer, (10, 0, 20, 10)))
assert iou(outer, (0, 0, 5, 5)) == 0.25
