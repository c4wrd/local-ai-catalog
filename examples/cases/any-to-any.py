"""Find the first broken handoff

An end-to-end success rate conceals which component needs work. The rows below are four independent requests. Each flag says whether a reviewer accepted the captured input, the semantic answer and the final rendered output, in order. Count a failure against the earliest broken stage so a bad microphone cannot also count as a synthesis error.

The result assigns one case to each stage and one to success. The output system saw only two valid answers, so its conditional success is one half. Replace the flags with observations from saved intermediate results. If your runtime exposes only the final output, mark the cause unresolved instead of inferring hidden stage failures.
"""

from collections import Counter

stages = ["input", "reasoning", "render"]
runs = [(1, 1, 1), (0, 0, 0), (1, 0, 0), (1, 1, 0)]
counts = Counter()
for row in runs:
    first = next((s for s, ok in zip(stages, row) if not ok), "pass")
    counts[first] += 1
print(dict(counts))
assert counts["pass"] == 1 and counts["render"] == 1
