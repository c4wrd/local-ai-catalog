"""Editorial notes and artifact diagnostics for the frozen Hub metadata."""

from pathlib import Path
from collections import defaultdict
import re
import ast

labs = {}
for line in Path("scripts/task-labs.tsv").read_text().splitlines():
    task, method, score, debug, caution, related = line.split("|")
    assert task not in labs
    labs[task] = (method, score, debug, caution, related)


def exercise(task):
    path = Path("examples/cases", task + ".py")
    source = path.read_text()
    tree = ast.parse(source)
    title, setup, interpretation = ast.get_docstring(tree).split("\n\n")
    code = "\n".join(source.splitlines()[tree.body[0].end_lineno :]).strip()
    return f"""## Offline lab · {title}

{setup}

```python
{code}
```

{interpretation}

[Download this Python exercise](../../files/examples/cases/{task}.py) · [All task labs](../../exercises/)

The exercise uses synthetic inputs and Python 3.11+ standard libraries. It checks a calculation or data transformation independently of any checkpoint.
"""


def task_reference(task, tasks, sample):
    method, score, debug, caution, related = labs[task]
    counts = defaultdict(int)
    for m in sample:
        counts[m.get("library_name") or "unspecified"] += 1
    libraries = ", ".join(
        f"{key} ({n})"
        for key, n in sorted(counts.items(), key=lambda pair: -pair[1])[:4]
    )
    candidates = "\n".join(
        f"| {i} | [{m['id']}](../../catalog/?model={m['id']}) | {m.get('library_name') or 'unknown'} | {m['downloads']:,} |"
        for i, m in enumerate(sample[:5], 1)
    )
    return f"""## Input and output

{method}

## Worked scoring example

{score}

## Troubleshooting

{debug}

**Compare with [{tasks[related]["label"]}](../{related}/).** Use the [benchmark worksheet](../../evaluation/benchmark-design/) to record the test split and grading rule.

{exercise(task)}
## Candidate selection

{caution}

Most frequent library labels in the 100 sampled records, with counts — {libraries}. Missing metadata does not rule out a working runtime. The scores above are illustrative calculations. The table below reports Hub activity, not measured performance.

| Rank | Local catalog entry | Library | Downloads |
| ---: | --- | --- | ---: |
{candidates}
"""


def category(path):
    name = path.lower().split("/")[-1]
    if name.endswith(".index.json"):
        return "Shard maps"
    if any(
        name.startswith(x)
        for x in (
            "optimizer",
            "scheduler.pt",
            "rng_state",
            "training_args",
            "trainer_state",
        )
    ):
        return "Training state"
    if any(
        x in name
        for x in (
            "tokenizer",
            "vocab",
            "merges",
            "processor",
            "special_tokens",
            "spiece",
            "chat_template",
        )
    ):
        return "Input processing"
    if name.endswith(
        (
            ".safetensors",
            ".gguf",
            ".onnx",
            ".bin",
            ".pt",
            ".pth",
            ".ot",
            ".h5",
            ".msgpack",
            ".aicmodel",
            ".ckpt",
            ".onnx_data",
        )
    ):
        return "Tensor or runtime files"
    if name.endswith((".json", ".yaml", ".yml", ".toml")):
        return "Configuration"
    return "Other assets"


def size(n):
    if n >= 2**30:
        return f"{n / 2**30:,.3f} GiB"
    if n >= 2**20:
        return f"{n / 2**20:,.2f} MiB"
    return f"{n:,} B"


extra_notes = {
    "Qwen/Qwen2.5-0.5B-Instruct": "Use the native Qwen2 causal loader and the stored chat template. Compare the last prompt IDs with the assistant generation marker before testing stop behavior. The chat, API and evaluation scripts in [Examples](../../examples/) use this as their intended CHAT directory.",
    "Qwen/Qwen2.5-Coder-7B-Instruct": "The native weight set is split. Collect all four pieces named by the Safetensors index. Grade edits on [withheld code tests](../../language/coding-models/) and verify the format for completion versus chat-based repair.",
    "Qwen/Qwen3-4B-Instruct-2507": "This tree identifies the Qwen3 architecture. Use a runtime that implements it and keep all three indexed pieces. Test a constrained response with the native template before porting prompt settings from Qwen2.5.",
    "mistralai/Mistral-7B-v0.1": "A base checkpoint is suited to [continued pretraining](../../training/pretraining/). Compare one complete weight representation with a second only if both are needed. Record the evaluation context and sliding-window behavior of the chosen implementation.",
    "meta-llama/Llama-3.2-3B-Instruct": "The original consolidated weights and the Transformers representation have different loading conventions. Choose the format your runtime expects. Keep an authorized copy of the terms and verify the exact end-of-turn handling.",
    "openai/whisper-tiny": "Preserve audio feature extraction, vocabulary and generation settings. The [speech example](../../examples/) expects a 16 kHz mono WAV. Compare automatic language detection to an explicitly selected language on short recordings.",
    "google/ddpm-cat-256": "Use a DDPMPipeline with its saved denoiser and scheduler. Run the [image exercise](../../examples/) twice with the same seed before testing independent samples. This is a narrow unconditional baseline with no prompt encoder.",
    "stabilityai/stable-diffusion-xl-base-1.0": "Choose a pipeline directory or a compatible single-file conversion. For the component route, verify that both text encoders, both tokenizers, the U-Net, scheduler and VAE resolve without external downloads. Establish a base-only image before adding a refiner.",
    "HuggingFaceTB/SmolVLM-256M-Instruct": "The native architecture is Idefics3. Choose the matching processor, image placeholder formatting and one working weight representation. The [red square test](../../examples/) exercises the visual path. Change the color to detect prompt-only answers.",
    "HuggingFaceTB/SmolLM2-135M": "The [training exercises](../../examples/) target this small Llama-style causal checkpoint. Inspect query and value module names before inserting adapters. Keep the base separately from output-lora and check that the tokenizer is identical on reload.",
}


def artifact_reference(m, fs, task, is_leader):
    config = m.get("config") or {}
    architecture = (
        ", ".join(config.get("architectures") or []) or "not specified by the snapshot"
    )
    parent = (m.get("cardData") or {}).get("base_model")
    if isinstance(parent, list):
        parent = ", ".join(parent)
    groups = defaultdict(list)
    for f in fs:
        groups[category(f["path"])].append(f)
    summary = "\n".join(
        f"| {label} | {len(items)} | {size(sum(f['bytes'] for f in items))} |"
        for label, items in sorted(groups.items())
    )
    largest = sorted(fs, key=lambda f: -f["bytes"])
    top = "\n".join(f"- `{f['path']}` · {size(f['bytes'])}" for f in largest[:5])
    hashed = [f for f in fs if f["sha256"]]
    total = sum(f["bytes"] for f in fs)
    covered = sum(f["bytes"] for f in hashed)
    flags = []
    if groups["Training state"]:
        flags.append(
            "Separate training state from an inference-only copy. Keep optimizer state for resumption only when the remaining training environment is also recoverable."
        )
    for idx in groups["Shard maps"][:4]:
        flags.append(
            f"Read `{idx['path']}` for the exact files of that representation. Verify each referenced path relative to the index directory."
        )
    if any(re.search(r"-\d{5}-of-\d{5}", f["path"]) for f in fs):
        flags.append(
            "Numbered pieces are present. Match the prefix and part count before treating a set as complete."
        )
    formats = sorted(
        {Path(f["path"]).suffix for f in groups["Tensor or runtime files"]}
    )
    if len(formats) > 1:
        flags.append(
            f"Found {', '.join(formats)}. Check which files are parallel exports and which components must be loaded together. Keep the configuration for the exact backend you test."
        )
    if not groups["Input processing"]:
        flags.append(
            "No obvious tokenizer or processor filename was detected. Check for embedded metadata or an external preprocessing package before copying the weights."
        )
    if not flags:
        flags.append(
            "Keep the original directory structure for the first offline test. After it passes, remove optional formats only from a separate test copy and compare outputs."
        )
    caution = labs[task][3] if is_leader else extra_notes[m["id"]]
    checklist = "\n".join("- " + s for s in flags)
    first_hash = (
        f"\n\nCaptured SHA-256 for `{hashed[0]['path']}`\n\n`{hashed[0]['sha256']}`"
        if hashed
        else ""
    )
    return f"""## Runtime and dependencies

{caution}

| Captured field | Value |
| --- | --- |
| Architecture | {architecture} |
| Parent reported on card | {parent or "unspecified"} |
| Created on the Hub | {m.get("createdAt", "unknown")[:10]} |
| Full repository | {size(total)} across {len(fs)} paths |

A reported parent describes lineage. A merged export may contain all weights, while an adapter needs a compatible base. Confirm this distinction with a disconnected load test.

## What occupies the space?

The following groups use filenames as hints. The full tree includes all variants and is not a GPU memory estimate.

| Group | Paths | Stored size |
| --- | ---: | ---: |
{summary}

### Largest files

{top}

### Acquisition checks

{checklist}

## Integrity coverage

The inventory has upstream SHA-256 values for **{len(hashed)} of {len(fs)} paths**, covering {size(covered)}. Establish a separate local baseline for the remaining {len(fs) - len(hashed)}. [All file paths and hashes](../../files/inventory.json) · [Offline verifier instructions](../../preservation/integrity-checks/).{first_hash}

## Scoring the Hub task

{labs[task][1]}

{labs[task][2]}

These examples explain the Hub category. Use them only if the checkpoint supports the required inputs and outputs. They are not benchmark results for this repository.
"""
