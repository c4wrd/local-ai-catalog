---
title: Decide what to preserve under a storage budget
---
The highest-value archive is one you can restore. For a small team, the first decision is which capabilities must remain available on a machine you actually own. The second is which exact files and software support them. Summing every download offered by a publisher answers a different question.

This plan uses recorded file sizes from all 62 inventoried repositories. The [file-set definitions](../../files/bundles.json) are editorial selections made from the frozen inventory. They are separate from the original observations. The [planner](../../catalog/) lets you inspect, edit and export the choices. No credentials are needed to use it. It performs no download or cloud operation.

## Begin with four distinct jobs

A small support team wants to answer a short chat request, handle a more complex document question, retrieve passages and transcribe recordings. It can keep a small chat checkpoint as a diagnostic fallback even if the larger one usually handles generation. A speech model alone will not answer questions, and a retrieval encoder alone cannot generate prose.

| Repository and candidate | Role | Full GB | Candidate GB |
| --- | --- | ---: | ---: |
| [Qwen2.5 0.5B](../../catalog/?bundle=Qwen/Qwen2.5-0.5B-Instruct) | Basic response and template fixture | 1.000 | 1.000 |
| [Qwen3 4B](../../catalog/?bundle=Qwen/Qwen3-4B-Instruct-2507) | Larger instruction baseline | 8.061 | 8.061 |
| [MiniLM L6](../../catalog/?bundle=sentence-transformers/all-MiniLM-L6-v2) | Passage embeddings | 0.977 | 0.092 |
| [Whisper Tiny](../../catalog/?bundle=openai/whisper-tiny) | Speech recognition | 0.609 | 0.155 |

These four P0 sets add up to **9.308 decimal GB** before the runtime, documents, saved index, backup copies and working space. If you only have 10 GB of free storage, this is a poor fit. A partially completed restore can require both compressed and expanded copies. Start with the smaller chat model, the encoder and speech recognition, about 1.247 GB of candidate files. Add the larger model after a restore rehearsal establishes available headroom.

## Compare three preservation choices

| Scenario | Full repositories | Example file sets |
| --- | ---: | ---: |
| Four P0 records | 10.646 GB | 9.308 GB |
| All 16 P0, P1 and P3 records | 157.326 GB | 57.353 GB |
| All 62 inventories including Review | 4,835.305 GB | 1,008.620 GB |

The final row includes repositories whose terms, dependencies or suitability remain unresolved. It is an accounting comparison, not a purchasing recommendation. The other 5,141 catalog records lack complete file inventories. Multiplying these averages by the catalog size would bias the estimate toward popular and deliberately selected repositories.

At a 100 GB ceiling, choosing **Suggest full trees** produces 15 records and about 80.41 GB. Choosing **Suggest file sets** includes all 16 for about 57.35 GB. This change is possible because some releases include interchangeable representations. The order is editorial priority followed by ascending size within each priority. This greedy selection does not maximize measured model quality. The P0 button selects only the four starting roles. Every suggestion replaces the current selection, so export an existing plan first.

## Walk through the largest difference

The [SDXL base tree](../../catalog/?bundle=stabilityai/stable-diffusion-xl-base-1.0) is about 76.913 GB. It includes multiple ways of expressing the same computation. The 13.879 GB candidate uses a component layout with both text encoders, both tokenizers, scheduler, U-Net, VAE and root metadata. It deliberately avoids alternate graph formats, single-file copies and alternate precision tensors. If your tool requires a single-file checkpoint, select that route instead and establish which configuration it expects outside the file.

For [WhisperKit](../../catalog/?bundle=argmaxinc/whisperkit-coreml), the difference comes from choosing one compiled model family member out of a directory containing many. The selected path is specific to a platform. An archival copy intended for migration may justify retaining a second, more portable format. Record the rationale in your own decision log.

For [the clothing segmenter](../../catalog/?bundle=mattmdjaga/segformer_b2_clothes), optimizer state matters for resuming training, while an inference copy needs the segmentation weights, label mapping and preprocessor. Removing optimizer state is appropriate only if you accept that you cannot resume from that training state.

## Understand what the file rules can prove

The native Safetensors recipe retains root-level tensor files, root metadata and the pooling directory where present. Indexed weight shards remain grouped. A PyTorch binary candidate includes the named binary and supporting metadata. Other recipes use explicit paths for a particular GGUF variant, projector, compiled directory, voice or component graph. Where dependencies are unclear, some records retain the full repository as a conservative comparison.

The build checks that every selector matched files, that each selected path belongs to that repository and that selected bytes sum to the displayed value. It cannot infer every external dependency. The matching paths are visible even if the remote repository disappears. Read the actual license text and verify the selected code and assets on your own installation before marking a choice usable.

## Reconcile an export without opening the site

Save the exported acquisition.json file. The following uses only Python's standard library. It deliberately separates an unmeasured repository from an empty choice. A digest count describes upstream integrity information, not successful verification on disk.

```python
import json
from pathlib import Path

plan = json.loads(Path("acquisition.json").read_text())
total = 0
for record in plan["models"]:
    files = record["files"]
    if not files:
        print(record["id"], "unknown" if files is None else "empty")
        continue
    sizes = [f["bytes"] for f in files]
    if None in sizes:
        print(record["id"], "partial inventory")
        continue
    size = sum(sizes)
    assert size == record["selectedBytes"]
    missing = sum(not f.get("sha256") for f in files)
    print(record["id"], size, "bytes", missing, "unverified digests")
    total += size
print("Known selected GB", total / 1e9)
```

## Define completion per capability

Record a pass or fail for each test below. Include the exact runtime, processor version, model revision and input fixture. Keep the unmodified plan as the proposed state and a separate manifest of the files actually restored.

1. **Chat.** Load the small model from a fresh directory. Compare the template IDs and verify that a short reply stops. Repeat with the larger model using its own template.
2. **Search.** Rebuild a tiny index. Check that the expected source is present in the first three results for every known question. Verify behavior on one genuinely unsupported question.
3. **Speech.** Decode a short recording with a known name, number and pause. Compare the reference transcript and verify that silence does not create a plausible sentence.
4. **Disconnected operation.** Restart the machine or use an isolated fresh environment. Run all three checks with networking unavailable. Inspect any attempted download and preserve the missing component separately if permitted.
5. **Recovery.** Restore the independent second copy into a new location. Recompute digests and time the full procedure, including runtime setup. A verified object store alone does not establish recovery time.

## Connections

[License review](../../preservation/license-review/) · [Integrity checks](../../preservation/integrity-checks/) · [Storage classes](../../preservation/s3-storage-classes/) · [Recovery targets](../../preservation/disaster-recovery/)
