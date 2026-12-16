"""Score compositional prompts by constraint

Ask for two blue cups and one red plate. Annotate count, color and spatial placement independently. A system can perform well on every marginal score while failing to satisfy the whole prompt. Use the same random seeds for a paired prompt comparison.

Three of four images satisfy each individual constraint, but only one satisfies all three. For a small comparison, keep the image grid with its seed IDs. Review whether the model is consistently binding the correct color to the wrong object.
"""

checks = [(1, 1, 1), (0, 1, 1), (1, 0, 1), (1, 1, 0)]
single = [sum(c) / len(checks) for c in zip(*checks)]
combined = sum(map(all, checks)) / len(checks)
print(single, combined)
assert single == [0.75] * 3 and combined == 0.25
