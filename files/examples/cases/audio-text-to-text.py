"""Check dependence on event order

Ask exactly the same binary question about each clip and its time-reordered counterpart. The first clip contains a bell followed by a knock. The second contains the same intact sounds in the opposite order. Reversing the waveform itself would change the sound identity and introduce a second variable.

Five of eight individual answers are correct, but only two pairs are entirely correct. A respondent that always says yes can be right half the time without hearing anything. In a larger evaluation randomize which event comes first, log clip IDs and hold the wording fixed.
"""

pairs = [("yes", "no"), ("yes", "yes"), ("no", "yes"), ("yes", "no")]
hits = sum((a == "yes") + (b == "no") for a, b in pairs)
consistent = sum(pair == ("yes", "no") for pair in pairs)
print(hits, "of", 2 * len(pairs), "individual answers")
print(consistent, "of", len(pairs), "complete pairs")
assert (hits, consistent) == (5, 2)
