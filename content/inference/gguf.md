---
title: "GGUF"
---
GGUF packages named tensors and metadata such as tokenizer settings. Different tensors in a single file may use different quantization types.

## Read the container from the outside in

A GGUF file begins with a magic signature and version, followed by counts, typed metadata, tensor descriptors and aligned tensor payloads. Metadata can identify architecture, tokenizer, special tokens, context settings and prompt template. A descriptor gives a tensor's name, shape, numerical type and offset. The loader needs both a parser for the container and an implementation of the underlying network.

For a common little-endian version 3 file, this small Python check reads only the first 24 bytes. It never loads weights into memory.

```python
import struct
with open("model.gguf", "rb") as f:
    header = f.read(24)
magic, version, tensors, fields = struct.unpack("<4sIQQ", header)
assert magic == b"GGUF" and version == 3
print(tensors, fields)
```

A successful header check cannot detect a missing tail or damaged tensor. Compare full size and digest before relying on the file.

## Distinguish shards from variants

Names ending in 00001-of-00003 and 00002-of-00003 are parts of one split. A Q4 and a Q8 file with otherwise matching names usually represent alternate conversions. Pick one compatible set and retain every numbered part of that set. For multimodal runners, verify any separate projector belongs to the same base revision. Keep the exact launch command and a short fixture with the archive.

## Read a memory-mapped model without mistaking a pointer for data

Large files are sometimes stored outside Git and represented in the Git tree by short text pointers. The archive directory may list a plausible filename while the local copy contains only a few lines of text. Read the first bytes before attempting to parse a multi-gigabyte file. A GGUF model begins with the ASCII bytes GGUF. A Git LFS pointer usually starts with a version line and includes an object digest and intended size.

```python
from pathlib import Path
def identify(file):
    p = Path(file)
    with p.open("rb") as stream:
        prefix = stream.read(128)
    if prefix.startswith(b"GGUF"):
        return "container signature", p.stat().st_size
    if prefix.startswith(b"version https://git-lfs.github.com/spec/"):
        return "pointer only", p.stat().st_size
    return "unexpected header", p.stat().st_size
```

A complete signature still leaves questions about the version, quantization scheme, expected tensor count and architecture. If the first shard loads and subsequent parts fail, compare every part to the same repository revision and ensure naming was preserved. Renaming files for a personal catalog can break automatic discovery. Use a descriptive parent directory instead.

## Estimate a mixed-precision payload

If 90% of weight values are stored at an effective 4.5 bits including block metadata and 10% at 16 bits, the mean is 5.65 bits. This is why multiplying every parameter by the headline four-bit label can underestimate the file size. Measure actual paths in the [planner](../../catalog/) where an inventory exists.

## Try it locally

Inspect the loader summary for architecture, tensor types and context. For split files collect every numbered part and open the first shard with a compatible loader.

## What can go wrong

A similarly named projector may be required for images. A successful text response does not verify multimodal support.

## Connections

[llama.cpp](../../inference/llama.cpp/) · [Integrity checks](../../preservation/integrity-checks/)

[Further reading online](https://github.com/ggml-org/llama.cpp)
