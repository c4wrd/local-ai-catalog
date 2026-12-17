---
title: "Local runtimes by language model family"
---
A checkpoint defines weights and configuration. The tokenizer maps text to IDs. A chat template supplies the role boundaries used during training. The inference engine implements the architecture and numerical format. The HTTP interface exposes an already loaded engine. A successful HTTP request tests only part of this chain.

## Prepare an isolated run

Keep the model, tokenizer, template, loader version, native libraries and checksums together. On the target, disconnect external networking while retaining loopback. Start a fresh shell in a directory containing [probe.py](../../files/examples/probe.py) and [probes.json](../../files/examples/probes.json). Use a second shell for a server. Record the exact model path and binary version before each run. Run one server at a time on the example port.

**Native CPU.** Use a local installation of the [example packages](../../files/examples/requirements.txt). Check the directory contains a config, tokenizer and Safetensors weights. The following examples assume each path contains the corresponding verified model. Use only the line matching the checkpoint you have.

```bash
python probe.py 1  --cpu ./gpt2
python probe.py 7  --cpu ./opt-125m
python probe.py 52 --cpu ./SmolLM2-135M
python probe.py 60 --cpu ./SmolLM2-135M-Instruct
python probe.py 5  --cpu ./Qwen3-0.6B --limit 768
python probe.py 38 --cpu ./Llama-3.2-1B-Instruct
```

A model with one billion float32 parameters needs about 3.73 GiB just for the values. Include temporary buffers and cache in your capacity check. If a historical repository supplies only pickle weights, the CPU probe will refuse it. Keep that failure visible and choose a reviewed Safetensors release with separately documented provenance.

**GGUF with llama.cpp.** Example 88 uses the Qwen2.5-0.5B-Instruct GGUF repository. Select one supported quantization and all parts of that variant. Substitute the actual filename below. A split model usually starts from the first shard with the other shards alongside it. Verify the startup log identifies the architecture, context and chat template.

```bash
llama-server --version
llama-server -m ./weights/chosen.gguf -c 2048 --host 127.0.0.1 --port 8080 --alias local
```

In the client shell, confirm the served name and run the same classification probe as the native checkpoint.

```bash
curl --noproxy '*' http://127.0.0.1:8080/v1/models
python probe.py 88 --port 8080 --alias local
```

Check the binary's local help if a flag is missing. GGUF describes a container. Support for a particular architecture, tokenizer or low-bit tensor block depends on the build. If the model starts but emits role headers, inspect the embedded template and end tokens before changing sampling.

**Accelerated native server.** For example 16, use an approved Llama 3.1 installation and a compatible vLLM environment with adequate accelerator memory. This server belongs in its own environment because it may pin a different PyTorch build. The path points to a complete local repository.

```bash
export HF_HUB_OFFLINE=1
vllm serve ./Llama-3.1-8B-Instruct --served-model-name local \\
  --host 127.0.0.1 --port 8080 --max-model-len 4096
```

From the client shell, run `python probe.py 16 --port 8080 --alias local`. At two bytes per value, eight billion parameters require about 14.9 GiB before the cache and workspaces. Reducing context can release cache capacity. It cannot reduce the storage occupied by those weights.

## Family-specific checks

### GPT-2, DistilGPT-2, OPT and SmolLM2

Cases 1, 46 and 50 end at the word “was” without trailing whitespace. A byte-level tokenizer can encode the leading space with the next word. Preserve the exact prefix and inspect generated IDs. A decoded continuation starting with a space can be correct. Compare the first word before judging later repetition. For OPT and SmolLM2 base, cases 7 and 52 use demonstrations. A base decoder can carry on writing additional examples. Measure the first line separately. SmolLM2-Instruct case 60 switches to role-based input.

### Qwen2.5, Qwen3 and Qwen Coder

Cases 15 and 88 test the same decision through two formats. Compare template output first. For Qwen3 releases that support a thinking switch, keep the switch fixed across runs. To inspect its effect with a compatible local tokenizer, run the following in the native environment.

```python
from transformers import AutoTokenizer
t = AutoTokenizer.from_pretrained("./Qwen3-0.6B", local_files_only=True)
messages = [{"role": "user", "content": "Reply with 17."}]
for enabled in (True, False):
    ids = t.apply_chat_template(messages, tokenize=True,
                                add_generation_prompt=True,
                                enable_thinking=enabled)
    print(enabled, len(ids), t.decode(ids[-24:], skip_special_tokens=False))
```

Identical IDs may mean the template ignores the argument. Check the saved template before attributing any timing difference to reasoning. The Instruct-2507 release has different behavior from the original hybrid models. For Coder cases 37, 45 and 80 compare exact formatting with parsed array equality. A syntactically valid answer can still have the wrong slice boundary.

### Llama, TinyLlama, Mistral and Gemma

Run cases 16, 38, 83, 84 or 91 with their own templates. Llama 3 instruct checkpoints use role headers and turn terminators. Older Mistral instruction checkpoints can use instruction delimiters. Gemma instruction templates may require a user turn first. TinyLlama chat uses a different serialization from Llama 3. Never paste role markers into a user message when the server will apply a template again. A double wrapper can cause the model to answer an imaginary second user.

Case 91 is a converted AWQ checkpoint. Verify quantization metadata, group size, zero-point handling and kernel support. Compare against the same parent and prompt before blaming the family for malformed identifiers. Keep access approval and redistribution conditions with gated models.

### DeepSeek, GPT-OSS and GLM

DeepSeek-R1 case 21 and its Qwen distillation case 98 share a clock problem. They have different model architectures and resource requirements. For an engine that separates reasoning and final text, score the final field and record whether the budget was exhausted. A distilled model requires its own tokenizer and template. Full routed models can demand multiple devices even when the active parameter count per token looks manageable.

GPT-OSS cases 6 and 30 require a runtime that understands the Harmony conversation format and the stored weight representation. Inspect the returned final message. If only control tokens appear, check channel parsing. For GLM cases 49 and 75 compare the Japanese strings after serialization, then verify the server implements the particular release. An unsupported architecture error calls for a compatible reviewed runtime. Do not enable arbitrary repository code as a generic fix.

### Other conversions and large models

For MLX variants 76 and 77, stage the supported Apple runtime on matching hardware. For FP8 and NVFP4 variants check device capability, tensor layout and scaling kernels. A runtime that expands weights into a wider format can exhaust memory despite a small file. For a mixture of experts, account for all resident experts. Start with one short prompt and inspect actual memory before increasing concurrency.

## Connections

[100 requests](../model-examples/) · [Comparison protocol](../comparison-protocol/) · [Context windows](../context-windows/) · [Troubleshooting](../../troubleshooting/)
