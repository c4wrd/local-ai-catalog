"""Compare consistency when the image changes

Reviewers create matched image pairs where the question stays fixed and the correct answer changes. Grade individual accuracy, then require both answers in a pair to be correct. A constant guess can receive partial credit on individual images despite ignoring visual evidence.

Four individual answers out of six are correct, but only one complete pair passes. Compare with a blank-image control before interpreting the gap. Keep alternative spellings or equivalent number words in a reviewed normalization dictionary rather than accepting arbitrary substrings.
"""

truth = [("red", "blue"), ("two", "one"), ("yes", "no")]
given = [("red", "blue"), ("two", "two"), ("yes", "yes")]
matches = [[a == b for a, b in zip(t, g)] for t, g in zip(truth, given)]
print(sum(map(sum, matches)), sum(map(all, matches)))
assert sum(map(sum, matches)) == 4 and sum(map(all, matches)) == 1
