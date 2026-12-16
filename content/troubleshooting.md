---
title: Troubleshooting a local model
---
Start with a short fixed input, a fresh process and the smallest known-compatible checkpoint. Record the last successful stage. Replacing the model, changing the driver and shortening context at the same time makes the result difficult to interpret.

## The model will not load

1. **Missing path or configuration** — Pass the directory containing the configuration the runtime expects. A parent directory with several cached revisions is ambiguous. Check that symlinks still resolve after copying.
2. **Unexpected end of file** — Compare sizes and hashes with the [file inventory](../models/). A tiny text file in place of a multi-gigabyte tensor may be a Git LFS pointer. Verify [every shard in the index](../preservation/repository-snapshots/).
3. **Unknown architecture** — Compare the configuration's model type with the runtime version. Check both architecture and packing support. If a checkpoint requests custom code, review that code and its dependencies before use.
4. **Out of memory before the first token** — Check whether weights were expanded to a higher precision and whether the server reserves cache at startup. Try a single request with a small maximum context. Use the [weight budget](../quantization/precision-budgets/) and [cache calculation](../hardware/kv-cache/) separately.

## It loads but replies are wrong

| Symptom | First controlled test | What the result tells you |
| --- | --- | --- |
| Empty reply | Print raw output IDs including special tokens | Immediate end marker points toward prompt or stop configuration |
| Echoed question | Slice only newly generated IDs in a decoder-only model | An exact removed prefix was client presentation |
| Repeated role markers | Compare saved and current rendered templates | Mismatched delimiters can start a new turn |
| Garbled characters | Round-trip a known sentence with the saved tokenizer | Failure before generation isolates text processing |
| Incorrect local facts | Supply the correct passage alone | Improvement points toward retrieval or prompt assembly |
| Different results after conversion | Compare top logits on a fixed prefix | Large shifts warrant checking parent and quantization |

## It runs but slows down

Time model load, first token and remaining tokens independently. A first request that is slow only once suggests loading, compilation or warmup. A progressive slowdown with conversation length suggests larger attention work or memory pressure. Test 128, 512 and 2,048 input tokens with the same 32-token output cap. Record actual generated lengths because stopping early changes totals.

For a server, compare one request and four concurrent requests. If aggregate throughput rises while individual requests miss a deadline, reduce concurrency or separate long-document requests. For a CPU, sweep [thread counts](../hardware/cpu-inference/). For GPU execution check [device placement](../hardware/multiple-gpus/).

## Training appears successful but deployment regresses

Reload the untouched base, then enable the adapter in the training runtime. Compare both against the merged export using identical token IDs. If enabling the adapter does nothing, check active module names, gradient updates and exact parent revision. If the merged export alone differs, inspect the merge precision. If the original training runtime also fails, [decode the supervised labels](../post-training/supervised-fine-tuning/) and confirm that held-out cases were never used to select prompt variants.

## Keep a reproducible incident record

Copy this template into the private project directory. Replace production requests with a minimal synthetic example before sharing a report.

```text
Model ID and complete revision
Selected weight filenames and digests
Runner, package, driver and OS versions
Hardware and free memory before loading
Rendered input, token IDs and generation settings
Expected property and observed result
Last known good configuration
Single change tested and outcome
```
