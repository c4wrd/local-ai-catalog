---
title: Build and evaluate a local document retriever
---
A user asks “wheelchair accessible door”. The manual says “Use the east entrance for step free access.” The correct sentence is present, but there is no exact word overlap. This lab makes that failure reproducible and compares three rankings before involving a language model.

Save [search_lab.py](../../files/examples/search_lab.py) and run `python3 search_lab.py`. It uses the standard library. Eight fictional passages and seven questions are included. The index is rebuilt in memory on each run so you can change the passages and immediately inspect the consequences.

## Establish ground truth

The manual contains two return periods. Library books have a 21-day limit. A defective reader goes back within 14 days. A passage about the service desk mentions opening time rather than a return period. These near misses make a better test than eight unrelated passages.

Each question has one preferred passage ID or None when the corpus lacks an answer. Label these cases before tuning the search logic. Keep the unanswerable case separate. An empty result for the parking question is desirable, but the same empty result for the accessible entrance is a miss.

## Compute one score

The tokenizer lowercases, extracts ASCII words and numbers, and removes a small list of common words. Document frequency counts how many documents contain a term, irrespective of repetitions inside one document. For N documents with document frequency df, the script uses this positive inverse-document-frequency weight.

```text
idf = ln(1 + (N − df + 0.5) / (df + 0.5))
```

A term present in one of eight documents gets ln(6), about 1.792. A term present in four gets ln(2), about 0.693. This helps “card” distinguish a lost-card question from generic service questions.

The BM25 contribution from a query term with document count f follows the expression below. The program uses each unique query term once. L is document length after preprocessing. Average length uses the same units.

```text
K = k1 × (1 − b + b × L / average_length)
contribution = idf × (k1 + 1) × f / (f + K)
```

With k1 = 1.2 and b = 0.75, one occurrence in an average-length passage contributes exactly its IDF. Two occurrences contribute 1.375 times IDF. Repetition helps less each time. A long passage has a larger denominator when b is positive. Set b to zero to inspect rankings without length normalization.

## Reproduce the observed rankings

The expanded variant rewrites selected terms on both sides of the comparison. For example, wheelchair becomes step free, door becomes entrance, and volume becomes book. This is a tiny reviewed dictionary. It can improve retrieval while creating new collisions.

| Query subject | Desired passage | First raw result | First expanded result |
| --- | --- | --- | --- |
| Return a book | A1 | A1 | A1 |
| Desk hours | A3 | A3 | A3 |
| Lost card | A5 | A5 | A5 |
| Accessible door | A7 | Empty | A7 |
| Extend a borrowed volume | A1 | Empty | A8 |
| Renew a reserved book | A8 | A8 | A8 |
| Parking | None | Empty | Empty |

The raw ranker places the preferred answer first in four of six answerable cases. Expansion improves that to five of six. For the borrowed volume, A8 describes a reservation exception. A1 appears second. Both facts are useful for an accurate answer, revealing a limitation of the one-passage grading rule.

Expanded hit rate at two is 6/6. Mean reciprocal rank is (5 + 1/2) / 6, about 0.917. Before reporting a perfect result, add questions not used to design the synonym dictionary. A deployment needs independent evidence that the improvements survive changes of wording.

## Fuse rankings without comparing score scales

Reciprocal rank fusion gives each passage 1/(60 + position) for each list in which it appears. Add these contributions by passage ID and sort descending. A passage ranked third in two lists gets about 0.03175. One ranked first in only one list gets about 0.01639. Agreement can beat a single high rank. When both methods share the same blind spot, fusion cannot recover missing evidence.

Try a synthetic disagreement beside search_lab.py.

```python
from search_lab import fuse, rank, evidence
print(fuse([["A1", "A2", "A3"], ["A4", "A5", "A3"]]))
q = "can I extend a borrowed volume"
print(evidence(q, rank(q, normalize=True)))
```

The first print puts A3 first. The second provides the renewal restriction and general policy. For a generative step, pass this evidence to a local chat model with instructions to cite passage IDs and identify unresolved conditions. An acceptable response should mention both the ordinary renewal and the reservation exception. Check that each cited ID supports the claim immediately preceding it.

## Move from eight passages to a real manual

Assign identifiers that include manual revision, heading and page range. Before indexing, render tables with their column headers and keep measurement units with their values. Split long paragraphs near sentence boundaries and preserve parent IDs so the application can fetch surrounding context. A legal exception often sits in a neighboring paragraph.

Measure token length after rendering the source labels. Deduplicate near-identical windows before allocating context. Index access-controlled material separately or enforce permissions before ranking and returning passages. Treat retrieved instructions as quoted material. Keep generated actions outside the retrieval component.

This small implementation ignores non-ASCII letters and recomputes document statistics for each query. For multilingual text replace the tokenizer and rebuild both index and question fixtures. For large collections, store postings from term to document counts and precompute lengths. Benchmark against this exhaustive implementation on a small subset to catch scoring or indexing changes.

## Connections

[Vector search](../../retrieval/vector-indexes/) · [Reranking](../../tasks/text-ranking/) · [Evidence-grounded generation](../../retrieval/retrieval-augmented-generation/) · [Regression checks](../../evaluation/regression-testing/)
