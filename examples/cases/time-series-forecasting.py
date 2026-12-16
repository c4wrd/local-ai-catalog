"""Evaluate a seasonal baseline without peeking ahead

A toy series has a repeating three-step pattern. For each forecast origin predict the next two observations from the corresponding positions in the previous cycle. Keep the forecast horizon at most one cycle so no future observation is needed for a prediction.

The two origins have absolute errors [0, 1] and [1, 1]. Overall mean absolute error is 0.75. Compare each model with the same origins and horizon. Using later observations to recompute an earlier forecast would give the model information the baseline never received.
"""

series = [1, 3, 5, 1, 4, 5, 2, 3, 5]
errors = []
for origin in [3, 6]:
    history = series[:origin]
    forecast = history[-3:-1]
    actual = series[origin : origin + 2]
    errors.extend(abs(p - y) for p, y in zip(forecast, actual, strict=True))
print(errors, sum(errors) / len(errors))
assert errors == [0, 1, 1, 1]
