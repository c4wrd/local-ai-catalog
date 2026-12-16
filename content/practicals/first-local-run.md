---
title: From a catalog entry to an offline chat model
---
Use this walkthrough when you can stage a checkpoint on a connected machine and need to prove that a second machine can use it with an empty cache. The target is a short CPU chat request on Linux. The commands below are a recipe. The Atlas includes the inventory and runner, but does not include or certify this checkpoint. For an experiment that trains its own weights, start with the [decoder lab](../train-a-decoder/).

## Read the record before allocating disk

[Qwen2.5-0.5B-Instruct](../../models/record-53/) is small enough for an initial transfer exercise. The frozen record lists 494,032,768 parameters. Its native weight file is 988,097,824 bytes. Storing all parameters in float32 would take about 1.84 GiB just for values. Budget additional memory for the runtime, loading buffers, prompt and attention cache. Check available disk separately for Python packages, caches, staging, and the final copy.

The proposed nine files total 999,602,607 bytes. The only omission from the captured tree is a 1,519-byte Git attributes file. Keeping the whole tree is reasonable here. Removing the tokenizer to save a few megabytes would make the package dependent on an external copy. A larger repository with several precision variants can have very different economics.

## Prepare the connected machine

Work from the extracted **site** archive in a fresh directory. Review the publisher's terms and [license checklist](../../preservation/license-review/) before acquiring or transferring files. The captured Apache-2.0 tag is a discovery aid. Confirm the actual license and any obligations for your use.

Use matching Linux architecture, Python 3.11 and system libraries on both machines. The example requirements cover several modalities and can download substantial GPU dependencies even for a CPU exercise. Review package versions and security advisories first. These are historical example pins. Use a tested CPU wheel source if disk is tight.

```bash
python3.11 -m venv staging
. staging/bin/activate
python -m pip wheel -r files/examples/requirements.txt --wheel-dir wheels
python -m pip install --no-index --find-links wheels -r files/examples/requirements.txt
python -m pip check
python -m pip freeze > resolved.txt
```

Keep the wheel directory with the resolved version list. A list alone cannot recreate binaries when an index disappears. If an extension builds from source, record the compiler and shared library versions and check the wheel on the target.

## Preview the transfer and verify each file

Save this as `stage.py` next to `index.html`. Running `python stage.py` only prints the plan. After review, `python stage.py --fetch` requests the exact files by commit. Use a new destination for each attempt. A failed transfer leaves a partial directory for diagnosis. Only a completed run writes the checksum list.

```python
from pathlib import Path
import hashlib, json, shutil, sys

def read(name):
    return json.loads(Path("files", name + ".json").read_text())

repo = "Qwen/Qwen2.5-0.5B-Instruct"
revision = "7ae557604adf67be50417f59c2c2f167def9a775"
record = next(r for r in read("models") if r["id"] == repo)
inventory = {f["path"]: f for f in read("inventory")[repo]}
paths = read("bundles")[repo]["paths"]
if record["revision"] != revision or any(Path(p).name != p or p in ("", "..") for p in paths):
    raise ValueError("Unexpected edition or path")
total = sum(inventory[p]["bytes"] for p in paths)
print(repo, revision, len(paths), total, *paths, sep="\n")
if sys.argv[1:] != ["--fetch"]:
    raise SystemExit

from huggingface_hub import hf_hub_download

root = Path("checkpoint")
root.mkdir()
checks = []
for p in paths:
    cached = hf_hub_download(repo_id=repo, filename=p, revision=revision)
    dest = root / p
    shutil.copyfile(cached, dest)
    with dest.open("rb") as stream:
        digest = hashlib.file_digest(stream, "sha256").hexdigest()
    item = inventory[p]
    if dest.stat().st_size != item["bytes"] or item["sha256"] not in (None, digest):
        raise ValueError(p)
    checks.append(f"{digest}  {dest}")
Path("checkpoint.sha256").write_text("\n".join(checks) + "\n")
```

The Hub cache may use symbolic links. Copying file contents makes the resulting directory portable. Only the weight file has a recorded SHA-256 in this inventory. The other eight digests establish a local baseline after acquisition. They cannot authenticate those files retroactively. Protect the new checksum list separately, retain the revision and review the configuration, template and license before running anything.

## Prove the package can move

Transfer `checkpoint/`, `checkpoint.sha256`, `wheels/`, `resolved.txt` and [run.py](../../files/examples/run.py) to an empty working directory. Verify the runner and wheel hashes against a trusted transfer manifest as well. Disconnect network access on the target and run the following from that directory.

```bash
set -e
sha256sum -c checkpoint.sha256
python3.11 -m venv runtime
. runtime/bin/activate
python -m pip install --no-index --find-links wheels -r resolved.txt
python -m pip check
export HF_HOME="$(mktemp -d)"
export HF_HUB_OFFLINE=1
python run.py chat ./checkpoint
python run.py eval ./checkpoint
```

The chat command asks why the sky appears blue. Read the output for relevance, repeated role markers and a clean ending. The evaluation command asks three arithmetic questions. It reports the decoded string, exact match, elapsed generation time and process peak memory. An answer of “4.” fails a strict comparison to “4”. Keep the raw string so a formatting error remains distinguishable from an arithmetic mistake. Peak memory is a running maximum across the process. Compare different models in separate processes.

## Diagnose the first failure

| Observation | Next check |
|---|---|
| The plan reports a different revision | Confirm all three JSON files came from the same edition. Never silently substitute the current branch. |
| The Hub rejects the revision | Check availability and access with the publisher. Document any replacement as a separate acquisition. |
| A wheel cannot install offline | Compare Python ABI, platform tags and system libraries. Rebuild the missing dependency on a compatible host. |
| Tokenization fails before generation | Check tokenizer configuration and template, then compare token IDs on both hosts for the same short message. |
| Output is empty | Inspect generated IDs before removing special tokens. Check whether the first ID is an end token and whether the prompt includes the assistant prefix. |
| The second host alone needs the network | Repeat on the staging host with an empty cache and inspect the missing path. Add the dependency explicitly and repeat the transfer. |

Record the host, runtime versions, prompt, output, peak memory and cold start time with the checksums. A passing chat run establishes that this execution path works. Before treating it as a durable archive, repeat after restoring from the storage tier you plan to use and evaluate on representative prompts.

## Connections

Use the [storage plan](../storage-plan/) to compare other candidates, the [restore lab](../restore-lab/) to simulate damaged transfers and the [calculators](../calculators/) to budget memory and retrieval time.
