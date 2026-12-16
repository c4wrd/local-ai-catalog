"""Calculate word error with dynamic programming

Every cell in an edit-distance table represents the minimum edits needed to turn a prefix of the reference into a prefix of the transcript. From a neighboring cell you can insert, delete or substitute. An exact match has zero cost. Keeping only the previous row bounds memory by transcript length.

The example requires two edits, giving 0.5 WER. Try adding five extra words. Error can exceed 100% because insertions are unbounded. For a corpus sum edit counts before dividing by total reference words. Averaging percentages gives short recordings excessive influence. Decide how to treat punctuation and numbers before normalizing.
"""


def distance(ref, hyp):
    row = list(range(len(hyp) + 1))
    for i, a in enumerate(ref, 1):
        new = [i]
        for j, b in enumerate(hyp, 1):
            new.append(min(row[j] + 1, new[-1] + 1, row[j - 1] + (a != b)))
        row = new
    return row[-1]


words = "we meet at noon".split()
edits = distance(words, "we meet soon".split())
print(edits, edits / len(words))
assert edits == 2
