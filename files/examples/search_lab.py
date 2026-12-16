"""Small document retrieval experiment. Standard library only."""

from collections import Counter
from math import log
import re

DOCS = {
    "A1": "Members may return a library book within 21 days. Renew once online.",
    "A2": "Return a defective reader to the service desk within 14 days.",
    "A3": "The service desk opens at noon Monday through Friday.",
    "A4": "The reading room opens at nine every day. Quiet hours start at six.",
    "A5": "A lost card costs five dollars to replace. Bring identification.",
    "A6": "A visitor badge costs two dollars and expires at closing.",
    "A7": "Use the east entrance for step free access. The west entrance has stairs.",
    "A8": "Online renewal is unavailable when another member has reserved the book.",
}
QUERIES = [
    ("how many days to return a book", "A1"),
    ("when does the service desk open", "A3"),
    ("cost to replace a lost card", "A5"),
    ("wheelchair accessible door", "A7"),
    ("can I extend a borrowed volume", "A1"),
    ("how do I renew a reserved book", "A8"),
    ("where can I park a car", None),
]
STOP = set("a an and the at to is does how can when i for do has".split())
EXPAND = {
    "wheelchair": "step free",
    "door": "entrance",
    "volume": "book",
    "extend": "renew",
    "open": "opens",
    "renewal": "renew",
    "cost": "costs",
}


def tokens(text, normalize=False):
    result = []
    for word in re.findall(r"[a-z0-9]+", text.lower()):
        if word not in STOP:
            result.extend(EXPAND.get(word, word).split() if normalize else [word])
    return result


def rank(query, docs=DOCS, normalize=False, k1=1.2, b=0.75):
    counts = {key: Counter(tokens(text, normalize)) for key, text in docs.items()}
    n = len(counts)
    avg = sum(sum(c.values()) for c in counts.values()) / n
    scores = Counter()
    for term in sorted(set(tokens(query, normalize))):
        df = sum(term in c for c in counts.values())
        weight = log(1 + (n - df + 0.5) / (df + 0.5))
        for key, c in counts.items():
            if term in c:
                length = sum(c.values())
                scale = k1 * (1 - b + b * length / avg)
                scores[key] += weight * (k1 + 1) * c[term] / (c[term] + scale)
    return sorted(scores, key=lambda key: (-scores[key], key))


def fuse(lists, constant=60):
    scores = Counter()
    for ranking in lists:
        for position, key in enumerate(ranking, start=1):
            scores[key] += 1 / (constant + position)
    return sorted(scores, key=lambda key: (-scores[key], key))


def evidence(query, ranking, count=2):
    if not ranking:
        return "No matching passage"
    return "\n".join([query, *(f"[{key}] {DOCS[key]}" for key in ranking[:count])])


if __name__ == "__main__":
    for query, gold in QUERIES:
        raw = rank(query)
        expanded = rank(query, normalize=True)
        print(
            query,
            "gold",
            gold,
            "raw",
            raw[:2],
            "expanded",
            expanded[:2],
            "fused",
            fuse([raw, expanded])[:2],
        )
    print(evidence(QUERIES[3][0], rank(QUERIES[3][0], normalize=True)))
