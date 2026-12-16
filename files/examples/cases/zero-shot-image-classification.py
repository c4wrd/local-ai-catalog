"""Avoid giving a category extra votes for synonyms

Suppose two phrases describe the same class and a third describes a different one. Summing phrase probabilities can favor the class with more phrases. Compare that procedure with averaging identical scores within each class before normalization. This tiny example uses identical per-phrase scores for clarity.

Counting separate phrases gives the first category two thirds of the mass. Combining its identical prompts before scoring reduces the result to half. Real prompt embeddings are rarely identical. Normalize each vector, average within class, renormalize the centroid and record every template used.
"""

from math import exp

phrases = {"crane bird": [1, 1], "construction crane": [1]}
votes = {k: sum(exp(x) for x in v) for k, v in phrases.items()}
means = {k: exp(sum(v) / len(v)) for k, v in phrases.items()}


def share(values):
    return values["crane bird"] / sum(values.values())


print(share(votes), share(means))
assert share(votes) > share(means) == 0.5
