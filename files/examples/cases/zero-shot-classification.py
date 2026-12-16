"""Test whether labels compete or stand alone

Compare two normalization rules. First normalize entailment evidence across the whole label list. Then normalize the entailment and contradiction logits for each label independently. The latter can assign high scores to multiple true categories at once.

Adding an equally supported category drops the first exclusive score from about 0.88 to 0.47. The independent score is unchanged. These values illustrate the math only. Check the label map and neutral-class treatment in the actual inference implementation before reproducing its probabilities.
"""

from math import exp


def first(scores):
    return exp(scores[0]) / sum(exp(s) for s in scores)


before = first([3, 1])
after = first([3, 1, 3])
independent = first([3, 0])
print(round(before, 2), round(after, 2), round(independent, 2))
assert after < 0.5 < before
