---
title: "Adapter merging"
---
Merging adds the scaled adapter update into base weights. This simplifies deployment but removes the ability to switch adapters cheaply.

## Decide whether to merge

Keep adapters separate when switching tenants or tasks on a shared base. Merge when the target engine expects an ordinary dense checkpoint. A merged model contains the base parameters and may have different distribution obligations from the adapter alone. Preserve the original base identifier and adapter even if the merged version is the only one deployed.

For a standard LoRA linear layer the merged matrix is W + (alpha/r)BA. A zero update must leave W unchanged. Two compatible adapters can be combined numerically by adding weighted updates, but the resulting network is nonlinear. A half-and-half weight blend does not promise half-and-half behavior.

## Verify a PEFT export

```python
import torch
from peft import PeftModel
from transformers import AutoModelForCausalLM, AutoTokenizer

base = AutoModelForCausalLM.from_pretrained("./base", local_files_only=True)
tok = AutoTokenizer.from_pretrained("./output-lora", local_files_only=True)
net = PeftModel.from_pretrained(base, "./output-lora").eval()
batch = tok("Question: Two plus two?\nAnswer:", return_tensors="pt")
with torch.no_grad():
    before = net(**batch).logits.clone()
    merged = net.merge_and_unload().eval()
    after = merged(**batch).logits
print((after-before).abs().max().item())
```

Use an unquantized compatible base and a fixture from the adapter's domain. Compare several prompts, the highest-scoring IDs and held-out accuracy. Small rounding differences depend on dtype. Large differences warrant checking the parent, active adapter, trainable auxiliary modules and embedding resize history. Only then save the merged weights and tokenizer into a fresh directory and reload them offline.

## Try it locally

Reload the pinned base in higher precision, attach the adapter and compare fixed-input logits before and after merge_and_unload. Export the tokenizer alongside the merged model.

## What can go wrong

Quantization introduces rounding. Quantize once after the merge where possible and retain the original adapter and configuration for recovery.

## Connections

[LoRA](../../post-training/lora/) · [Precision budgets](../../quantization/precision-budgets/) · [Integrity checks](../../preservation/integrity-checks/)

[Further reading online](https://huggingface.co/docs/peft/en/developer_guides/lora)
