"""Count-based language model and evaluation. Python 3.11+, standard library."""

from collections import Counter, defaultdict
from math import exp, log
from random import Random

TRAIN = [
    "the river runs",
    "the river flows",
    "the river runs",
    "the road bends",
    "the road ends",
]
TEST = ["the river flows", "the road bends"]


def fit(sentences):
    counts = defaultdict(Counter)
    for sentence in sentences:
        words = ["<start>", *sentence.split(), "<end>"]
        for a, b in zip(words, words[1:]):
            counts[a][b] += 1
    return counts


def distribution(counts, history, vocabulary, alpha=1):
    if alpha <= 0:
        raise ValueError("Smoothing must be positive")
    row = counts.get(history, Counter())
    total = sum(row.values()) + alpha * len(vocabulary)
    return {w: (row[w] + alpha) / total for w in vocabulary}


def perplexity(counts, sentences, vocabulary):
    losses = []
    for sentence in sentences:
        words = ["<start>", *sentence.split(), "<end>"]
        for a, b in zip(words, words[1:]):
            probs = distribution(counts, a, vocabulary)
            losses.append(-log(probs.get(b, probs["<unk>"])))
    return exp(sum(losses) / len(losses))


if __name__ == "__main__":
    counts = fit(TRAIN)
    vocab = sorted({w for row in counts.values() for w in row} | {"<unk>"})
    p = distribution(counts, "river", vocab)
    print("Vocabulary", vocab)
    print("After river", {w: round(prob, 4) for w, prob in p.items()})
    print("Uniform perplexity", len(vocab))
    print("Test perplexity", round(perplexity(counts, TEST, vocab), 4))
    rng = Random(7)
    for _ in range(4):
        sentence = ["the"]
        for _ in range(8):
            probs = distribution(counts, sentence[-1], vocab)
            word = rng.choices(vocab, weights=list(probs.values()))[0]
            if word == "<end>":
                break
            sentence.append(word)
        print(" ".join(sentence))
