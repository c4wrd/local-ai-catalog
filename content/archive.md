---
title: Snapshot downloads
---
[JSON](../files/models.json) · [CSV](../files/models.csv) · [SQLite](../files/models.sqlite) · [File inventory](../files/inventory.json) · [Hub taxonomy](../files/taxonomy.json) · [Capture manifest](../files/manifest.json)

## Coverage

We requested 100 repositories per primary task sorted by reported downloads. Ten editorial selections add three unique repositories. The seven overlapping selections retain their original ranks. Popularity is time-sensitive and task tags can be incorrect. The manifest lists individual UTC observations and SHA-256 digests of gzip responses in the source archive.

## Selection key

P0 covers general local chat, retrieval and transcription. P1 adds specialized capabilities or alternative baselines. P2 is reserved for niche requirements. P3 identifies historical and educational references. Review means access, licensing or practical fit needs verification. Sample entries have no editorial assessment.

## Glossary

**Revision** is the repository commit. **Shard** means one piece of a split checkpoint. **LFS** stores large blobs addressed by digest. **Parameters** here are tensor counts reported by Hub Safetensors metadata, which may include duplicate or packed values. **Family** uses architecture metadata or the first name segment. **Quantization** is inferred from naming. Both are search aids. **GB** uses decimal units and **GiB** uses powers of two.

A file inventory covers one full repository tree. A missing digest means no LFS SHA-256 was reported. Review all [dependencies](../preservation/dependency-preservation/) and [terms](../preservation/license-review/) separately.

## Use the snapshot without a network

Extract the website ZIP to an empty directory containing index.html, then run the following from that directory. Open the displayed loopback address in a browser. Serving the directory locally lets the browser load the search index and JSON files. Direct file URLs can prevent those reads.

```bash
python3 -m http.server 8000 --bind 127.0.0.1
```

The source archive separately preserves compressed API responses and the build scripts. External papers, model cards, pretrained weights, dependency wheels and cloud services are outside the website archive. Use the [standalone first lab](../start/) even when none are available.

## Query the frozen database

Save the SQLite export as models.sqlite. This example uses Python's standard library to list the smallest fully inventoried P0 entries. Bytes describe the entire repository, including alternative formats. The result is a starting list for manual review.

```python
import sqlite3
with sqlite3.connect("file:models.sqlite?mode=ro", uri=True) as db:
    query = """
        SELECT id, license, round(bytes / 1e9, 3) AS gb, revision
        FROM models WHERE priority='P0' AND bytes IS NOT NULL
        ORDER BY bytes
    """
    for row in db.execute(query):
        print(*row)
```

The tasks column is a JSON object keyed by task slug. Values 1 through 100 indicate positions within the observed result set. A null rank means an editorial addition outside that sample. Join file inventories by exact repository ID. A missing entry is unknown size and cannot be used as a zero-byte estimate.
