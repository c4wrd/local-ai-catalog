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

## Predict the number of updates

{{< experiment "training" >}}

For eight microbatches of two rows, a loader containing 35 rows yields 17 full two-row batches and one single-row batch. Group the first 16 microbatches into two complete updates. The last two microbatches together contain three rows. Either take a final correctly normalized update or deliberately discard and report those rows. Dividing the final loss by eight regardless of actual count will suppress its contribution.

## Why equivalence can fail

Even with perfect denominators, accumulation differs from processing one large batch when a forward pass uses batch statistics. Batch normalization can see a different mean and variance. Contrastive learning can draw negatives only from the current microbatch. A retrieval encoder trained with a batch of 64 may compare a query against 63 other examples. Eight batches of eight with accumulation provide only seven same-batch negatives per query unless the implementation explicitly exchanges or caches representations.

To debug an apparent mismatch, disable random layers, use a fixed order and compare accumulated gradients to a reference before any optimizer step. Compute the maximum absolute difference and the norm of the difference divided by the norm of the reference, guarding against zero. Large errors concentrated at the final microbatch suggest a denominator or partial-window problem. Small differences distributed across many parameters can arise from floating-point summation order.

## Try it locally

Compare a batch of eight with four batches of two. Divide equal-sized mean losses by four, accumulate gradients, then clip and step once. Disable dropout during this equivalence check.

## What can go wrong

For variable-length sequences weight each microbatch by valid tokens. Averaging unequal means biases the update toward short examples.

## Connections

[Sample packing](../../post-training/sample-packing/) · [Distributed training](../../training/distributed-training/)

[Further reading online](https://pytorch.org/docs/stable/notes/ddp.html)
