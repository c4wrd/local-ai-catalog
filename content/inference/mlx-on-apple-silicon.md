---
title: "MLX on Apple Silicon"
---
MLX uses unified memory shared with the OS. Lazy evaluation means an operation can be scheduled before its results are materialized.

## Plan around a shared pool

Apple Silicon can let compute units access the same physical memory. The operating system, browser, other applications and model all compete for that memory. A machine with 16 GB installed cannot devote all 16 GB to model weights. A desktop that begins swapping heavily can deliver acceptable short tests and unusable long conversations.

Use a model directory converted for a compatible MLX LM release. Preserve the quantization group size, bit depth and tokenizer. A GGUF distribution for another runtime is a separate artifact choice.

```python
from mlx_lm import load, generate
model, tokenizer = load("./mlx-model")
prompt = tokenizer.apply_chat_template(
    [{"role":"user","content":"Give one example of evaporation."}],
    tokenize=False, add_generation_prompt=True)
print(generate(model, tokenizer, prompt=prompt, max_tokens=64))
```

This assumes a chat checkpoint with a saved template. For a base model pass a plain prefix. Run the same question twice, then lengthen the input while keeping the output cap fixed. Watch memory pressure and swap activity in Activity Monitor. If a fresh launch is fast but long sessions stall, shorten retained history and repeat before selecting a smaller weight variant.

## Account for deferred computation

Timing only the construction of a chain of array operations can be misleading in a lazy execution system. The work may happen when a later operation needs the result. To understand the difference, use a small matrix on a machine with MLX installed and explicitly materialize the output before stopping the timer.

```python
import time
import mlx.core as mx
x = mx.ones((1024, 1024))
mx.eval(x)
start = time.perf_counter()
y = x @ x
scheduled = time.perf_counter()
mx.eval(y)
done = time.perf_counter()
print("scheduled", scheduled-start, "complete", done-start)
```

Repeat after a warmup and avoid printing tensors inside the timed region. The first run can include compilation and allocation. Real token generation also depends on tokenizer work, host scheduling, cache movement and sampling, so a matrix benchmark cannot substitute for the intended application.

## Archive a portable comparison

If your organization has both Apple Silicon and Linux machines, keep a small set of prompts rendered with the native template. Store the original text, token IDs, expected answer properties and runtime-specific conversion settings. Compare multiple adapters and weight variants against those fixtures. A successful MLX conversion does not imply the same folder will work with an unrelated GGUF or CUDA runtime. Budget for a second representation if cross-platform recovery is important.

## Try it locally

Use mlx_lm.generate --model ./model --prompt Hello with a converted checkpoint. Time complete generation and watch system memory pressure while extending context.

## What can go wrong

Swap can make a technically loadable model unusably slow. Leave room for the OS and record conversion settings.

## Connections

[KV cache](../../hardware/kv-cache/) · [Precision budgets](../../quantization/precision-budgets/)

[Further reading online](https://github.com/ml-explore/mlx-lm)
