"""Check that pooling ignores padding

The last row below represents a padding token whose hidden representation happens to have large components. An attention mask used inside a transformer does not automatically apply to a later mean reduction. Explicitly remove padded rows before taking the average.

Appending an arbitrary padding row leaves the pooled value [1, 2] unchanged. Try replacing the mask with all ones. The axis lengths still look correct, but the representation changes. For last-token pooling choose the last valid index according to the actual padding side rather than assuming the final array slot is meaningful.
"""


def pooled(states, mask):
    valid = [x for x, keep in zip(states, mask, strict=True) if keep]
    if not valid:
        raise ValueError("empty sequence")
    return [sum(col) / len(valid) for col in zip(*valid)]


states = [[2, 0], [0, 4]]
result = pooled(states + [[90, 50]], [1, 1, 0])
print(result)
assert result == pooled(states, [1, 1]) == [1, 2]
