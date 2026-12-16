"""Compute overlap with an ignore region

Some datasets use a reserved value for pixels a reviewer could not classify. Remove those pixels before computing the union as well as the intersection. The arrays below are flattened rows of a binary foreground mask, with 255 representing uncertain ground truth.

One overlap among three union pixels yields IoU 1/3. Including the uncertain fifth pixel as definite background would penalize an ungraded prediction. For a class absent from both masks, set an explicit convention such as excluding it from the macro average, and record the number of evaluated classes.
"""

truth = [1, 1, 0, 0, 255]
pred = [1, 0, 1, 0, 1]
pairs = [(t, p) for t, p in zip(truth, pred) if t != 255]
intersection = sum(t and p for t, p in pairs)
union = sum(t or p for t, p in pairs)
print(intersection, union, intersection / union)
assert (intersection, union) == (1, 3)
