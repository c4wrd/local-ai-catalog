---
title: "Transformers"
---
Auto classes select an implementation from configuration. A tokenizer or processor converts user input to tensor fields consumed by the model.

## Choose the correct head

AutoModel usually returns hidden states. AutoModelForCausalLM adds a next-token projection. AutoModelForSequenceClassification returns scores for a sequence. AutoModelForSeq2SeqLM handles conditional encoder–decoder generation. A successful load with newly initialized head weights can still yield meaningless output. Inspect warnings about missing and unexpected parameters.

## Run a CPU completion

This example expects a small locally saved decoder-only base such as SmolLM2-135M. Start with one prompt and no device placement automation. Use the [example dependencies](../../files/examples/requirements.txt).

```python
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM
path = "./base"
tok = AutoTokenizer.from_pretrained(path, local_files_only=True)
model = AutoModelForCausalLM.from_pretrained(path, local_files_only=True).eval()
batch = tok("The river flows", return_tensors="pt")
with torch.inference_mode():
    out = model.generate(**batch, max_new_tokens=32, do_sample=False,
                         pad_token_id=tok.eos_token_id)
new_ids = out[0, batch.input_ids.shape[1]:]
print(len(new_ids), tok.decode(new_ids, skip_special_tokens=True))
```

Decoder-only generation normally returns the prompt followed by generated IDs. Slicing by input width removes the prefix. Encoder–decoder outputs are different and should not be trimmed this way. If the decoded string is empty, print the raw new IDs and compare them with end and padding IDs. Inspect tokenizer compatibility before assuming a broken checkpoint.

## Try it locally

Load a local directory with local_files_only=True. Inspect input names, shapes and attention masks. Use eval mode and inference_mode together for a repeatable baseline.

## What can go wrong

A missing implementation may request custom Python. Review code independently and leave trust_remote_code disabled by default.

## Connections

[Base and chat models](../../language/base-and-chat-models/) · [Local experiments](../../examples/)

[Further reading online](https://huggingface.co/docs/transformers/en/index)
