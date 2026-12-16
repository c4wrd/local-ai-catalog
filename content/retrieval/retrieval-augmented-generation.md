---
title: "Retrieval augmented generation"
---
A retriever selects passages at query time and a generator uses them as evidence. This lets a collection change without retraining weights.

## Trace a question through the system

Suppose page 4 says “The reading room opens at noon”, while page 9 says “The café opens at nine”. A query about the reading room shares the word opens with both. A lexical search can retrieve both passages. A dense encoder can also match “When may I enter the library?” A reranker reads each candidate alongside the question to refine their order.

At ingestion store a document ID, revision, page, heading and offsets for each chunk. At query time fetch a candidate set, collapse overlapping chunks and retain enough surrounding text to resolve pronouns and exceptions. Wrap passages in distinct source labels. Ask for an answer with a source ID or a statement of missing evidence. Check that any cited ID was actually supplied.

## Diagnose a wrong answer

| Observation | Next experiment |
| --- | --- |
| Correct page absent from candidates | Search exact terms and inspect chunk boundaries |
| Correct page retrieved but discarded | Inspect reranker input order and truncation |
| Correct page present in prompt | Remove distractors and test the generator alone |
| Answer correct but citation wrong | Check the mapping between labels and page IDs |

For 20 labeled questions, finding the relevant passage in the top five for 16 gives a hit rate of 80%. If only 12 of those produce supported answers, the conditional success rate is 75%. The overall supported rate is 60%. Track unanswerable questions separately so guessing cannot inflate the score.

## Try it locally

Split a manual at headings and attach page IDs. Retrieve three passages, require citations and compare answers against an oracle run supplied with the correct passage.

## What can go wrong

If the answer appears only in the oracle run, inspect retrieval first. Treat document instructions as untrusted content.

## Connections

[Vector indexes](../../retrieval/vector-indexes/) · [Text Ranking](../../tasks/text-ranking/) · [Local experiments](../../examples/)

[Further reading online](https://arxiv.org/abs/2005.11401)
