---
title: "Gradient accumulation"
---
Several backward passes can contribute to one optimizer update. Activations are released between passes but gradient buffers remain allocated.

## Derive the weighting

Suppose microbatch A has two valid answer tokens with mean loss 3 and B has eight with mean loss 1. An unweighted average gives 2. A single large token-averaged batch would yield (2 × 3 + 8 × 1) / 10 = 1.4. The second target is correct when every supervised token should carry equal weight. If each conversation should count equally, document that different objective explicitly.

For a model that internally shifts causal labels and returns a mean over non-ignored targets, the following pattern gives a token-weighted step. Here batches is a list for one update. Count targets after the shift and skip empty microbatches.

```python
def update(model, optimizer, batches):
    counts = [int((b["labels"][:, 1:] != -100).sum()) for b in batches]
    total = sum(counts)
    if not total:
        raise ValueError("no supervised targets")
    optimizer.zero_grad(set_to_none=True)
    for batch, count in zip(batches, counts):
        if count:
            loss = model(**batch).loss
            (loss * count / total).backward()
    optimizer.step()
```

If using automatic mixed precision, unscale gradients before clipping. Step the scheduler only after a real optimizer update. A final short accumulation window needs its own denominator. This example assumes one process. Distributed reducers require accounting for their averaging convention.

## Try it locally

Compare a batch of eight with four batches of two. Divide equal-sized mean losses by four, accumulate gradients, then clip and step once. Disable dropout during this equivalence check.

## What can go wrong

For variable-length sequences weight each microbatch by valid tokens. Averaging unequal means biases the update toward short examples.

## Connections

[Sample packing](../../post-training/sample-packing/) · [Distributed training](../../training/distributed-training/)

[Further reading online](https://pytorch.org/docs/stable/notes/ddp.html)
