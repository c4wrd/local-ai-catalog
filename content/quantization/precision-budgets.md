---
title: "Precision budgets"
---
A first approximation for weight bytes is parameter count multiplied by bits divided by eight. Scales, padding and uncompressed layers increase the stored size.

## Include block metadata

Quantization approximates a weight using a small code and a reconstruction rule. For symmetric integer quantization, choose a positive scale s, round weight/s to a nearby integer and clamp to the representable range. Multiply by s when reconstructing. Smaller groups can fit local ranges more closely but store more scales.

Suppose each group of 64 weights has one 16-bit scale and each weight uses four bits. A group costs 256 + 16 = 272 bits, or 4.25 bits per weight. Seven billion such weights need 3.71875 decimal GB, about 3.46 GiB. Add any higher precision tensors separately.

| Storage | Ideal bytes per billion values | Typical use |
| --- | ---: | --- |
| FP32 | 4,000,000,000 | Reference arithmetic |
| BF16 or FP16 | 2,000,000,000 | Dense inference or training |
| INT8 | 1,000,000,000 | Quantized tensors plus scales |
| Packed four-bit | 500,000,000 | Compressed weights plus metadata |

A file containing multiple alternate formats has a larger total than a single loaded variant. Conversely a loader can expand a compressed file to higher precision. Measure file bytes, steady resident memory and peak memory independently. Compare the same task before and after conversion to see whether compression is acceptable.

## Distinguish a storage saving from a speedup

A four-bit matrix stores more coefficients per memory transaction than a sixteen-bit matrix. During inference the kernel may have to read scale blocks, unpack bit fields, reconstruct values and multiply by higher precision activations. A bandwidth-bound decoder can benefit from moving fewer bytes. A small matrix or a prompt-heavy batch can spend more time unpacking than it saves in traffic.

Consider an eight-billion parameter model. At four effective bits the ideal weight traffic is four decimal GB per full dense pass. A device sustaining 200 GB/s could stream that payload 50 times per second. Treat this as an upper bound for one memory-bound single-token stream under those assumptions. Cache reads, dispatch, synchronization and other memory users lower it. Processing a batch can reuse the same weights across several tokens, so aggregate throughput can exceed the single-stream bound.

## Compare equivalent configurations

Measure the source and candidate with exactly the same tokenized input, cache dtype, output cap and batch size. Include time spent initializing the model separately. If the quantized runner chooses a smaller cache by default, report both changes. Preserve actual file byte counts and verify the number of layers on each device. A headline speedup after quantization can come from fitting the entire model on one GPU instead of transferring data between GPU and CPU.

{{< experiment "memory" >}}

## Try it locally

Seven billion parameters at four bits need at least 3.5 decimal GB in the ideal dense case. Add cache, temporary buffers and a measured runtime reserve.

## What can go wrong

Sparse models may activate only a fraction of weights per token but still need all experts accessible.

## Connections

[KV cache](../../hardware/kv-cache/) · [GPTQ](../../quantization/gptq/)

[Further reading online](https://huggingface.co/docs/transformers/en/quantization/overview)
