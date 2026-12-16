---
title: "Gradient accumulation"
---
Several backward passes can contribute to one optimizer update. Activations are released between passes but gradient buffers remain allocated.

## Try it locally

Compare a batch of eight with four batches of two. Divide equal-sized mean losses by four, accumulate gradients, then clip and step once. Disable dropout during this equivalence check.

## What can go wrong

For variable-length sequences weight each microbatch by valid tokens. Averaging unequal means biases the update toward short examples.

[Technical reference](https://pytorch.org/docs/stable/notes/ddp.html)
