---
title: "100 language model examples"
---
Find a repository with your browser's Find command. Each entry contains a frozen revision, input, output budget, a command to print the request and a second command to run against a local server. Related models share test inputs so you can compare variants. Rank follows the captured text-generation download order. It measures popularity in this sample, including automated testing traffic.

## Run the first example without a model

Save [probe.py](../../files/examples/probe.py) and [probes.json](../../files/examples/probes.json) side by side. Both are in the extracted site under `files/examples`. With Python 3.11 and no additional packages, try these commands there.

```bash
python probe.py 1
python probe.py 15
python probe.py 16
python probe.py 21 --limit 2048
```

The first prints a GPT-2 text prefix for the completions API. The second builds a Qwen ticket classification request. The third tests whether Llama preserves an identifier. The last allows DeepSeek-R1 more time to reach a final answer. These previews make no connections. Targets are grading criteria written for the Atlas. They are never sent to the model.

## Choose a way to run inference

For a small compatible native Safetensors model, follow the [first local run](../../practicals/first-local-run/) through package installation and file verification. Place the two probe files in the target working directory next to the checkpoint directory. Run the following for Qwen2.5-0.5B-Instruct.

```bash
python probe.py 15 --cpu ./checkpoint > qwen-result.json
```

This path forces float32 on CPU, uses the saved tokenizer and rejects remote model code. It can consume several times the weight file size. Use it only for small unquantized checkpoints supported by the installed Transformers release. It records token IDs for diagnosing formatting problems. A directory argument alone cannot prove which revision you loaded. Verify your manifest first.

For a larger or converted model, prepare a compatible local server using the [runtime recipes](../runtime-recipes/). The examples assume it already serves the named checkpoint as `local` on loopback port 8080. Replace the alias and port if necessary. Never send every command to one unchanged server and label the results as different models. The client does no automatic model switching or downloading.

## Browse all captured text generators

Mode is an initial test choice. Verify the actual tokenizer, template and runtime for any derivative. Use `--mode completion` to send raw text or `--mode chat` for a server that wraps user messages. A raw instruction is a different experiment from a templated one. Some releases require specialized engines or approved access. A request example establishes neither availability nor compatibility.

{{< probes >}}

## Read the result

A preview contains the case, route and request. An inference run adds elapsed seconds, result and grade. A server returning the following example response for case 16 earns a match.

```json
{"model":"local","choices":[{"message":{"role":"assistant","content":"AX-007"},"finish_reason":"stop"}]}
```

Surrounding whitespace is ignored. Extra punctuation or introductory text earns a mismatch. A reported length stop on nonempty text earns truncated even when the partial answer appears correct. Empty means the final text was missing or blank. Inspect means a human must review a nonempty continuation. For CPU runs check the raw ending and generated length manually because there is no server finish reason.

## Connections

[Runtime recipes](../runtime-recipes/) · [Comparison protocol](../comparison-protocol/) · [Model families](../model-families/) · [Catalog](../../catalog/)
