---
title: "GPU selection"
---
Capacity sets the largest resident workload while bandwidth and kernel support influence speed. Training requires extra state for gradients and optimizer moments.

## Turn a use case into a memory budget

For inference, add resident weights, active cache, temporary workspaces and other allocations on the device. For training also include saved activations, trainable gradients and optimizer state. Quantized inference support does not imply that a training kernel exists for the same device.

Consider a 12 GiB GPU with 7 GiB resident weights, a measured 1.5 GiB runtime overhead and a 1 GiB allowance for display and variability. That leaves 2.5 GiB. At 128 KiB of cache per token the arithmetic upper bound is 20,480 total tokens across requests. Four equal sessions would get about 5,120 each before allocator rounding or model limits. Test the actual concurrency instead of advertising that bound.

## Inspect a PyTorch installation

```python
import torch
print(torch.__version__, torch.version.cuda, torch.version.hip)
if torch.cuda.is_available():
    for i in range(torch.cuda.device_count()):
        free, total = torch.cuda.mem_get_info(i)
        print(torch.cuda.get_device_name(i), free / 2**30, total / 2**30)
```

PyTorch ROCm builds also expose many operations through the cuda namespace. Verify a matrix multiplication and the exact intended quantization kernel on the target system. If a standard operation works but a quantized layer fails, check the extension build and supported device architecture before changing the model.

## Measure the complete warm workload

PyTorch's peak counters are per device. Warm one request to initialize libraries, release its result and then reset the counters before the measured run. The existing model stays resident. The difference between the peak and the starting allocation approximates additional tracked tensor storage for this request.

```python
import torch
def measure(call, device=0):
    torch.cuda.synchronize(device)
    baseline = torch.cuda.memory_allocated(device)
    torch.cuda.reset_peak_memory_stats(device)
    result = call()
    torch.cuda.synchronize(device)
    peak = torch.cuda.max_memory_allocated(device)
    return result, {"resident_MiB": baseline / 2**20,
                    "extra_MiB": (peak-baseline) / 2**20,
                    "reserved_MiB": torch.cuda.max_memory_reserved(device) / 2**20}
```

This function needs a compatible accelerator installation. Native extensions and other processes can allocate memory outside PyTorch. Capture device-wide free memory too. If an application reuses a large preallocated cache, the extra allocation may be small despite limited capacity for more simultaneous requests.

## Translate a result into a purchasing decision

Suppose a short chat uses 9 GiB peak and a long document uses 13 GiB on a borrowed card. A 12 GiB target requires a change to the long-document path. Measure the effect of a shorter context, more compact weights and host offloading separately. If only offloading works, compare interactive delay against the user's actual tolerance. A workload that technically loads but misses every response deadline is a poor fit.

## Try it locally

On an 8 GB card start with a small quantized model. At 16 or 24 GB test larger contexts or batches separately. Measure peak allocation after warmup and a full request.

## What can go wrong

Driver reservations reduce usable capacity. Check NVIDIA CUDA or AMD ROCm support for the exact card and runtime before buying.

## Connections

[KV cache](../../hardware/kv-cache/) · [Multiple GPUs](../../hardware/multiple-gpus/) · [QLoRA](../../post-training/qlora/)

[Further reading online](https://pytorch.org/docs/stable/notes/cuda.html)
