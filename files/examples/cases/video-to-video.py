"""Remove duplicate frames at chunk boundaries

A long sequence is processed as overlapping segments. If predictions are concatenated blindly, each overlap adds extra time. Track source IDs through the pipeline and keep one emitted result per source frame. This fixture retains the first result for each ID.

Ten predicted frames correspond to eight unique source frames. A streaming export needs to keep order as well as uniqueness. When overlapping predictions disagree visually, blend corresponding images before emitting one frame per timestamp. Dropping duplicates will not by itself eliminate a style jump.
"""

chunks = [[0, 1, 2, 3], [2, 3, 4, 5], [6, 7]]
outputs = [i for group in chunks for i in group]
unique = list(dict.fromkeys(outputs))
print(len(outputs), len(unique))
assert unique == list(range(8))
