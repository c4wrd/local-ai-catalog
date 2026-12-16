---
title: "QLoRA"
---
The base is stored in low precision while learned adapters and computation use higher precision. NF4 encodes blocks using a codebook suited to normally distributed weights. Scale metadata adds overhead.

## Trace storage and computation separately

An NF4 block stores a small integer code for each weight and a scale for the block. A lookup table maps each code to a representative normalized value. Multiplying by the scale reconstructs an approximation. During a matrix operation a compatible kernel uses higher precision arithmetic on reconstructed values while the persistent base stays compressed. Double quantization compresses some scale metadata too.

A seven-billion parameter base has a theoretical four-bit payload of 3.5 GB. Add unquantized components, scale blocks, adapters, gradients and optimizer state. Activations can dominate on long sequences. A single BF16 tensor with shape (1, 4096, 4096) occupies 32 MiB. Many such intermediates may be needed for backward.

## Isolate an out-of-memory failure

| First failure | Likely pressure | First experiment |
| --- | --- | --- |
| Loading weights | Dtype fallback or duplicate placement | Inspect module dtypes and device mapping |
| Forward pass | Sequence length or attention buffers | Halve token length at batch one |
| Backward pass | Saved activations | Enable recomputation and repeat |
| First optimizer step | Lazily allocated state | Verify frozen parameters and count trainable tensors |

The [local trainer](../../files/examples/train.py) uses a supported CUDA installation, NF4 storage and FP16 compute. Start with its small fixture before moving to a large base. Save the exact quantization settings and compare the adapter on the training representation and on any higher-precision export. Rounding differences in the base can change the behavior learned by the adapter.

## Compare a frozen four-bit base with a merged export

Think of the compressed base as W plus a reconstruction error E. During training the adapter learns a correction D while operating on W + E. A high-precision merge into the original yields W + D. This differs from the training path by E. Requantizing the merged result introduces another error, potentially with different block scales. None of these paths guarantees identical logits.

Evaluate the following configurations on a common small corpus.

| Run | Purpose |
| --- | --- |
| Dense parent | Establish the uncompressed reference |
| Quantized parent | Measure the base conversion cost |
| Quantized parent with adapter | Measure the improvement in the training configuration |
| Dense parent with adapter | Find out whether the learned correction transfers |
| Final export under the target runner | Measure the actual deployed result |

Save token-level loss, task success, repeated-output failures and peak memory. Use the same tokenizer and prompt serialization. If the training representation wins decisively, keeping the adapter separate with its original quantization recipe may be more valuable than one merged derivative.

## Check memory at the right time

A framework can allocate optimizer buffers only when a trainable parameter receives its first gradient. Measure before the forward pass, after backward and after at least one full optimizer step. For CUDA measurements synchronize before reading counters. Reserved memory includes reusable allocator blocks. Allocated memory measures live tensors tracked by that allocator. Other libraries and the driver can consume additional device memory.

## Try it locally

Load a supported model with four-bit NF4, prepare it for k-bit training and attach LoRA. Measure memory after the first optimizer step at two sequence lengths.

## What can go wrong

A four-bit base does not make activations four-bit. Reduce microbatch or use activation checkpointing if memory peaks during backward.

## Connections

[LoRA](../../post-training/lora/) · [Precision budgets](../../quantization/precision-budgets/) · [GPU selection](../../hardware/gpu-selection/)

[Further reading online](https://arxiv.org/abs/2305.14314)
