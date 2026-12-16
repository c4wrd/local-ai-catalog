"""Exact posterior mean for a two-point prior with Gaussian noise."""

from math import exp, sqrt
from random import Random
from statistics import mean


def predict(observed, retention):
    if not 0 < retention < 1:
        raise ValueError("choose a retention strictly between zero and one")
    # Prior puts equal mass on -1 and +1. Conditional means are ±sqrt(retention).
    scores = [
        -((observed - sqrt(retention) * x) ** 2) / (2 * (1 - retention))
        for x in (-1, 1)
    ]
    weights = [exp(s - max(scores)) for s in scores]
    prob = weights[1] / sum(weights)
    clean = 2 * prob - 1
    noise = (observed - sqrt(retention) * clean) / sqrt(1 - retention)
    return prob, clean, noise


def demo():
    rng = Random(8)
    source = [(rng.choice([-1, 1]), rng.gauss(0, 1)) for _ in range(2000)]
    for a in [0.95, 0.5, 0.05]:
        errors = []
        misses = 0
        for x, noise in source:
            y = sqrt(a) * x + sqrt(1 - a) * noise
            probability, estimate, predicted_noise = predict(y, a)
            recovered = (y - sqrt(1 - a) * predicted_noise) / sqrt(a)
            assert abs(recovered - estimate) < 1e-10
            errors.append((estimate - x) ** 2)
            misses += (probability >= 0.5) != (x > 0)
        print("retention", a, "MSE", round(mean(errors), 4), "sign errors", misses)
    print("ambiguous", predict(0, 0.5))


if __name__ == "__main__":
    demo()
