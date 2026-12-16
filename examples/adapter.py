"""A two-answer policy with one frozen feature projection. Standard Python."""

from math import exp, log, log1p


def sigmoid(x):
    if x >= 0:
        return 1 / (1 + exp(-x))
    return exp(x) / (1 + exp(x))


def softplus(x):
    return max(0, x) + log1p(exp(-abs(x)))


def dot(a, b):
    return sum(i * j for i, j in zip(a, b, strict=True))


def margin(x, base, a, b):
    # Two output logits [s, 0]. Only the first has an adapter update.
    return dot(base, x) + b * dot(a, x)


def update(x, target, base, a, b, rate, beta=None, reference=None):
    # target +1 prefers Billing, -1 prefers Access.
    s = margin(x, base, a, b)
    if beta is None:
        z = target * s
        slope = target
    else:
        z = beta * target * (s - reference)
        slope = beta * target
    loss = softplus(-z)
    gradient = -slope * sigmoid(-z)
    # Both gradients use the original a and b, before either is updated.
    next_b = b - rate * gradient * dot(a, x)
    next_a = [v - rate * gradient * b * xi for v, xi in zip(a, x, strict=True)]
    return next_a, next_b, loss


if __name__ == "__main__":
    base = (0.0, 0.0)
    a, b = [1.0, -1.0], 0.0
    invoice, login = (1, 0), (0, 1)
    print("Initial probability", sigmoid(margin(invoice, base, a, b)))
    a, b, loss = update(invoice, 1, base, a, b, rate=0.2)
    print("SFT loss", round(loss, 5), "A", a, "B", b)
    print("After SFT", round(sigmoid(margin(invoice, base, a, b)), 5))
    # Freeze the supervised margin before learning from a preference pair.
    ref = margin(login, base, a, b)
    for step in range(3):
        a, b, loss = update(login, -1, base, a, b, rate=0.2, beta=0.5, reference=ref)
        probability = sigmoid(-margin(login, base, a, b))
        print(
            "DPO",
            step,
            "loss before",
            round(loss, 5),
            "P(Access) after",
            round(probability, 5),
        )
    merged = [w + b * v for w, v in zip(base, a, strict=True)]
    for x in (invoice, login, (1, 1)):
        assert abs(dot(merged, x) - margin(x, base, a, b)) < 1e-12
    print("Merged weights", merged)
