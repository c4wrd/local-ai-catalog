---
title: "QLoRA"
---
The base is stored in low precision while learned adapters and computation use higher precision. NF4 encodes blocks using a codebook suited to normally distributed weights. Scale metadata adds overhead.

## Try it locally

Load a supported model with four-bit NF4, prepare it for k-bit training and attach LoRA. Measure memory after the first optimizer step at two sequence lengths.

## What can go wrong

A four-bit base does not make activations four-bit. Reduce microbatch or use activation checkpointing if memory peaks during backward.

[Technical reference](https://arxiv.org/abs/2305.14314)
