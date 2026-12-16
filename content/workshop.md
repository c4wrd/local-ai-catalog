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

## Grade a run without a separate scoring package

Add this helper after classify. Save results for the unchanged base and each candidate. The three cases are diagnostics. Expand the set and freeze an independent test split before making a release decision.

```python
cases = [
    ("I changed phones and cannot sign in", "Access"),
    ("Where is my receipt?", "Billing"),
    ("Do you have weekend hours?", "Other"),
]
def report(predict, cases):
    labels = {"Access", "Billing", "Other"}
    rows = [(q, gold, predict(q).strip()) for q, gold in cases]
    correct = sum(gold == answer for _, gold, answer in rows)
    malformed = sum(answer not in labels for _, _, answer in rows)
    print(correct, "correct out of", len(rows), malformed, "format errors")
    for q, gold, answer in rows:
        if gold != answer:
            print(q, gold, repr(answer))
    return rows

report(classify, cases)
```

If “Billing.” appears instead of “Billing”, decide whether punctuation is permitted by the downstream application. Keep the strict score as a separate metric if a later normalization step is introduced. A run can improve format compliance without improving the underlying choice. Compare individual changes with the [regression method](../evaluation/regression-testing/).

## A complete update with no third-party packages

To understand the optimizer without a pretrained model, save [adapter.py](../files/examples/adapter.py) and run `python3 adapter.py`. It implements a deliberately smaller task than the three-way classifier above. There are two possible one-token answers, Billing and Access. An invoice is represented by x = (1, 0) and a login question by (0, 1). There is no natural-language encoder in this exercise.

The two logits are [s, 0]. The probability of Billing is sigmoid(s), or 1 / (1 + exp(−s)). Access gets the remainder. A frozen row W starts at (0, 0). A low-rank path adds b × (A · x) to the first logit. The second output stays at zero. This constrains the possible updates so the gradient can be followed by hand. A one-row matrix already has rank at most one, so the example teaches the mathematics rather than parameter savings.

### Step through supervised learning

Start A at (1, −1) and b at zero. For an invoice, A · x = 1. The initial score is zero, so both classes get 0.5. The correct answer is Billing. Cross entropy is −log(0.5) ≈ 0.69315. Its derivative with respect to the score is predicted probability minus target, or −0.5.

The derivative with respect to b is −0.5 times the hidden value 1. The derivative with respect to A is −0.5 times b times x, initially zero. Subtract the gradient times a learning rate of 0.2. Now b = 0.1 and A remains unchanged. The Billing probability becomes sigmoid(0.1) ≈ **0.52498**. The base has never changed.

### Add a preference pair

For a login example, Access is preferred to Billing. The script freezes the score after the supervised step as its reference. Access has logit zero, so the chosen-minus-rejected log probability is −s. The shared softmax denominator cancels in the subtraction. The first preference margin equals its reference and DPO loss starts at log(2), even though the two answers have different probabilities.

The program takes three preference steps with beta 0.5 and prints the loss before each step and the chosen probability after it. Change the preference sign from −1 to +1 and predict which direction the Access probability will move. Restore the original sign and set both A and b to zero. Neither factor now receives a useful gradient. This explains the asymmetric initialization used in the exercise.

### Check the export

The final loop compares the two-path computation with the merged row W + bA on three inputs, including one never used for training. A failure means the saved projection does not reproduce the computation. Passing the check establishes numerical equivalence on those inputs only. It makes no claim about how a real support classifier generalizes.
