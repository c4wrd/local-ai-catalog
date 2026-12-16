---
title: "LoRA"
---
A frozen projection W receives an update proportional to BA. With rank r, training uses r times the sum of input and output widths instead of their product. The adapter remains tied to the original checkpoint.

## Follow one update through the layer

For a column input x, a linear layer produces Wx. LoRA adds a second path. First compress x with a matrix A of shape rank × input width. Then expand with B of shape output width × rank. Scale the result and add it to the frozen output. The common scaling is alpha divided by rank. Other conventions exist, so keep the adapter configuration with the weights.

```text
x = [2, 3]       A = [1, -1]       B = [[2], [1]]
A x = -1         B(A x) = [-2, -1]
W x = [5, 7]     scale = 0.5       result = [4, 6.5]
```

The two output corrections are linked through one scalar. Increasing rank permits more independent directions. At common initialization A is random and B is zero, making the initial update neutral. A zero gradient for A on the first pass can therefore be normal. Check B first and inspect A again after an optimizer step.

## Plan an experiment

1. Identify target modules in the actual checkpoint. A query projection can be wider than a grouped value projection. Count each shape separately.
2. Start with rank 8, alpha 16 and query/value targets as a controlled baseline. Record which parameter names require gradients.
3. Run a few examples until their loss clearly falls. Compare held-out performance with the untouched base under identical prompts.
4. If the model underfits, test more targets at fixed rank, then higher rank at fixed targets. Keep the data order and update count comparable.

For 32 layers with two square 4096-wide targets each, rank 8 yields 4,194,304 adapter weights, or 8 MiB in BF16. Training also holds the frozen base, activations, gradients and optimizer state. A tiny adapter file does not predict training peak memory.

## Estimate the stored update

{{< experiment "rank" >}}

The calculator counts parameters in the selected projections only. For grouped-query attention, query and value output widths can differ. Calculate their costs independently and add them. If an embedding table or output head is also unfrozen, it can exceed all adapter matrices combined. Count actual gradients before accepting an estimated memory budget.

## Inspect the update path

For the [CPU decoder](../../practicals/train-a-decoder/), the model below begins with both B matrices at zero. Its first backward pass exposes the expected gradient asymmetry. Run beside route_lab.py with PyTorch installed.

```python
from route_lab import Decoder, rows, loss
net = Decoder()
net.enable()
objective = loss(net, rows()["train"][:24], "adapter")
objective.backward()
for name, p in net.named_parameters():
    if p.requires_grad:
        print(name, tuple(p.shape), p.grad.norm().item())
    else:
        assert p.grad is None
```

If all gradients are missing, check whether an inference-only context disabled automatic differentiation. If B gradients are present but B never changes, inspect the optimizer's parameter groups and whether the step is ever reached. If training outputs change but reloaded outputs do not, compare the serialized adapter keys with the trainable parameter names. Any auxiliary head trained outside the adapter also needs a defined export path.

## Try it locally

For a 4096-square projection and rank 8, train 65536 values instead of 16777216. Inspect named modules, target query and value projections first and log the trainable fraction.

## What can go wrong

Fused projections may use different names. Verify nonzero adapter gradients and compare enabled and disabled outputs on an identical prefix.

## Connections

[Gradient accumulation](../../training/gradient-accumulation/) · [QLoRA](../../post-training/qlora/) · [Adapter merging](../../post-training/adapter-merging/) · [From a base checkpoint to a tested adapter](../../workshop/)

[Further reading online](https://huggingface.co/docs/peft/en/developer_guides/lora)
