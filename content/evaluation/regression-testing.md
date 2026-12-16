---
title: "Regression testing"
---
A useful release test checks exact invariants and statistical quality separately. Tokenizer behavior can be exact even when accelerator arithmetic varies.

## Build a release fixture

Record input bytes, rendered token IDs, checkpoint revision, generation arguments and the expected property. A tokenizer fixture can require exact IDs. A brief summary might require preserving a date and omitting an unsupported claim. A service test might require valid JSON within a latency bound measured on a named machine.

Compare outputs by stable ID. Averages can hide complete turnover of mistakes. Here both versions score three out of four, but the changed cases matter.

```python
old = {"a": True, "b": True, "c": True, "d": False}
new = {"a": True, "b": False, "c": True, "d": True}
assert old.keys() == new.keys()
print("lost", [k for k in old if old[k] and not new[k]])
print("gained", [k for k in old if new[k] and not old[k]])
```

If case b is a critical invariant and d is a cosmetic improvement, the identical headline score conceals a blocking regression. Assign severity before reading the results.

## Locate the first divergence

Compare rendered text, then IDs, then the first differing next-token choice. If top logits are nearly tied, rounding can change an entire continuation. Check deterministic decoding and run on a common backend before blaming training. If only latency changes, compare cold and warm runs with identical batch sizes and prompt lengths.

## Try it locally

Freeze a handful of token IDs, schema checks and stop conditions. Run several seeds for creative tasks and compare failure counts with a known release.

## What can go wrong

An exact string assertion on free prose is brittle. Save raw outputs so a scoring change can be audited.

## Connections

[Benchmark design](../../evaluation/benchmark-design/) · [Disaster recovery](../../preservation/disaster-recovery/)

[Further reading online](https://github.com/EleutherAI/lm-evaluation-harness)
