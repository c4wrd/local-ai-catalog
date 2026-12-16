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
