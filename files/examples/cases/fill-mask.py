"""Rank alternatives without losing their original mass

Masking a position produces a score for every token. Convert the entire score vector to probabilities before extracting a shortlist. Renormalizing just the displayed candidates can make a weak first choice look more decisive than it was.

The top two candidates together account for about 73.1% of this toy vocabulary. A user seeing only these two should still see their original probabilities. Increase the vocabulary with several plausible synonyms and watch the total move. Multi-token substitutions require a separately defined scoring protocol.
"""

from math import exp

logits = {"bank": 2, "shore": 2, "river": 1, "hill": 1}
m = max(logits.values())
weights = {k: exp(v - m) for k, v in logits.items()}
prob = {k: v / sum(weights.values()) for k, v in weights.items()}
top = sorted(prob, key=prob.get, reverse=True)[:2]
mass = sum(prob[t] for t in top)
print(top, round(mass, 3))
assert round(mass, 3) == 0.731
