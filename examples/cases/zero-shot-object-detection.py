"""Separate localization errors from phrase errors

Review predictions already matched one-to-one with reference objects. Count how many boxes pass the overlap threshold and how many of those are attached to the correct phrase. Keep the original phrase text because similar words can refer to different regions.

Two boxes are localized and one of those is grounded correctly. The remaining box has the right phrase but insufficient overlap. Changing the text threshold cannot fix that localization error. In a full evaluation also count unmatched proposals and missed objects.
"""

matches = [
    (0.85, "red cup", "red cup"),
    (0.72, "bowl", "cup"),
    (0.38, "green cup", "green cup"),
]
located = [(ref, hyp) for overlap, ref, hyp in matches if overlap >= 0.5]
bound = sum(ref == hyp for ref, hyp in located)
print(len(located), "localized", bound, "correctly grounded")
assert (len(located), bound) == (2, 1)
