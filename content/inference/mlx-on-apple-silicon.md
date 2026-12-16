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

## Try it locally

Use mlx_lm.generate --model ./model --prompt Hello with a converted checkpoint. Time complete generation and watch system memory pressure while extending context.

## What can go wrong

Swap can make a technically loadable model unusably slow. Leave room for the OS and record conversion settings.

## Connections

[KV cache](../../hardware/kv-cache/) · [Precision budgets](../../quantization/precision-budgets/)

[Further reading online](https://github.com/ml-explore/mlx-lm)
