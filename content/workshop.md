---
title: From a base checkpoint to a tested adapter
---
This lab teaches a language model to return a short category for a support request. It uses fictional examples so the full data path can run locally. Start with the [training script](../files/examples/train.py), a small base checkpoint and the [example environment](../examples/).

## Define success before training

Use three exact answers, Billing, Access and Other. Treat extra words as a format error. Keep a table with one row per example containing its source group, text, target and split. A training row might be “My invoice shows the same charge twice” → Billing. Put paraphrases of this request in the same split.

Reserve distinct situations for evaluation. Try “I changed phones and cannot sign in” → Access, “Where is my receipt?” → Billing and “Do you have weekend hours?” → Other. Include ambiguous questions and decide in advance how to score them. Three cases can expose a broken pipeline, but they cannot establish production quality.

## Build a baseline

Use the same prefix for base and adapter. Copy the following function into train.py after loading the tokenizer and model. Call it before and after the optimizer step. For this experiment, keep the plain Question and Answer format already used by the training script.

```python
@torch.inference_mode()
def classify(question):
    prompt = "Question: " + question + "\nAnswer:"
    ids = tok.encode(prompt, add_special_tokens=False,
                     return_tensors="pt").to(model.device)
    result = model.generate(
        ids, attention_mask=torch.ones_like(ids), max_new_tokens=8,
        do_sample=False, pad_token_id=tok.eos_token_id
    )
    return tok.decode(result[0, ids.shape[1]:],
                      skip_special_tokens=True).strip()
```

A base model may continue writing the conversation. Count this as a failure even when the right word appears somewhere. Record raw predictions to separate formatting changes from category changes.

## Train a small adapter

Replace the pairs list with tuples of question, desired answer and plausible wrong answer. Start with these examples and add independently written cases for each class.

```python
pairs = [
    ("My invoice shows the same charge twice", "Billing", "Access"),
    ("The reset link expired", "Access", "Other"),
    ("Can I change the display language?", "Other", "Billing"),
]
```

Run the LoRA mode. The script accumulates one update across all pairs. To repeat it, wrap the example loop and optimizer step together in an epoch loop. Clear gradients at the start of each epoch with `opt.zero_grad(set_to_none=True)`. Log the mean training loss and check the held-out cases after each epoch. Select the earliest checkpoint that meets the validation target. Keep a separate untouched set for the final comparison.

## Diagnose changes

| Observation | Next check |
| --- | --- |
| No improvement even on training rows | Decode the supervised tokens and inspect adapter gradients. |
| Right label followed by a paragraph | Verify the end token contributes to loss and generation stops on that ID. |
| Every answer becomes Billing | Compare class counts and check whether token lengths weight the loss unevenly. |
| Good training accuracy, poor validation | Look for repeated phrasing and add examples from new situations. |
| New deployment gives different answers | Compare token IDs, base revision, adapter configuration and precision. |

## Preserve the result

Record the full base commit, adapter directory, tokenizer, environment, dataset hashes, random seed and validation outputs. Reload the unmodified base and attach the adapter using `PeftModel.from_pretrained(base, "output-lora")`. Use evaluation mode. Run the same fixed prompts before deleting any training environment.

If the supervised model knows the categories but prefers verbose answers, create [preference pairs](../post-training/preference-datasets/) contrasting a clean label with an otherwise correct verbose response. For a second training stage, use a fixed copy of the supervised policy as reference. The standalone [DPO exercise](../post-training/direct-preference-optimization/) instead starts from the original base, so it cannot be used unchanged for that second stage.
