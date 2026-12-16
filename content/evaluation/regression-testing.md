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

## Compare switches on the same cases

A change from 80 to 82 correct answers out of 100 can arise from two improvements and no losses, or from twenty improvements and eighteen losses. Those releases have different risk. Under a simple null model where either system is equally likely to win each independently discordant case, the direction count follows a binomial distribution. This exact two-sided calculation is useful for small counts.

```python
from math import comb
def paired_test(wins, losses):
    n = wins + losses
    if n == 0:
        return 1.0
    tail = sum(comb(n, i) for i in range(min(wins, losses)+1))
    return min(1.0, 2*tail / 2**n)
print(paired_test(2,0), paired_test(20,18))
```

Neither small net gain is compelling statistical evidence on its own. The test does not encode the cost of an error and assumes independent cases. Treat a lost critical requirement according to its operational severity even when the aggregate change is uncertain. Avoid repeatedly trying prompt variants against the same holdout and reporting only the winning test.

## Keep a minimum release packet

Save the old and new revisions, exact runtime, tokenized fixtures, expected properties and raw output records. Attach a short list of losses with a reason for each decision to accept or block release. Include the rollback path and the previous working artifact. Run one rollback rehearsal on the same machine so that an emergency does not depend on an unavailable download.

## Try it locally

Freeze a handful of token IDs, schema checks and stop conditions. Run several seeds for creative tasks and compare failure counts with a known release.

## What can go wrong

An exact string assertion on free prose is brittle. Save raw outputs so a scoring change can be audited.

## Connections

[Benchmark design](../../evaluation/benchmark-design/) · [Disaster recovery](../../preservation/disaster-recovery/)

[Further reading online](https://github.com/EleutherAI/lm-evaluation-harness)
