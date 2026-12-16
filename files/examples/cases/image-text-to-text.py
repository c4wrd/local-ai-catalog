"""Score a chart answer as structured fields

A system reports a series name, number and unit. Parse these fields separately, then check the complete tuple. This distinguishes a visual reading mistake from a missing unit and prevents a numerically correct answer about the wrong series from passing.

Each field independently reaches two out of three. Only the first row passes all checks. Use a numeric tolerance based on chart resolution, and convert units only if the evaluation policy explicitly allows it. A request for an exact table entry should have stricter bounds than a visually estimated line graph.
"""

gold = ("West", 12.0, "kg")
answers = [("West", 12, "kg"), ("West", 12, "g"), ("East", 10, "kg")]
checks = [
    (name == gold[0], abs(value - gold[1]) < 0.1, unit == gold[2])
    for name, value, unit in answers
]
print([sum(col) for col in zip(*checks)], sum(map(all, checks)))
assert sum(map(all, checks)) == 1
