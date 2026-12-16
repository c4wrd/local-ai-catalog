---
title: "Integrity checks"
---
A file digest verifies exact bytes when compared against a trusted manifest. Multipart ETags are unsuitable as general SHA-256 values.

## Verify an Atlas export locally

Open the catalog, select an inventoried repository, expand the file list and export JSON. Keep the model files in the same relative layout as the selected tree. Save [verify.py](../../files/examples/verify.py) alongside the export. The verifier uses Python 3.11 or later with no third-party packages. It reads files in chunks and makes no network requests.

```bash
python3 verify.py acquisition.json openai-community/gpt2 ./gpt2
echo $?
```

| Exit | Meaning | Follow-up |
| --- | --- | --- |
| 0 | Every selected file matched a supplied digest | Run the offline loading test |
| 1 | Missing file, size or hash mismatch, or invalid input | Inspect the message before replacing anything |
| 2 | Unverified files or a command-line error | Read the report and supply independent hashes if necessary |

A partial selection can pass even when it omits a needed shard. Files outside the selection are not assessed. Unavailable LFS hashes are common for small configuration files. A matching size alone cannot establish their identity.

## Establish a local baseline

From inside a reviewed Linux checkpoint directory, write a manifest outside that directory. Use a regular-file copy with symlinks resolved.

```bash
find . -type f -print0 | sort -z | xargs -0 sha256sum > ../local.sha256
sha256sum -c ../local.sha256
```

The first digest records what you actually received. It cannot prove the publisher's identity. Protect the baseline separately and verify its origin before each recovery exercise.

## Separate four kinds of identity

A repository commit identifies a versioned tree. A Git blob ID identifies an object encoded according to Git's object format. A Git LFS pointer can name a large object by its SHA-256 digest. A cloud object version identifies a particular stored version within its bucket and key. These values serve different purposes and should occupy different manifest fields. Comparing a Git commit string directly with the SHA-256 of a downloaded weight file cannot establish integrity.

For a selected model, map repository path, byte size, upstream digest when available, locally computed digest and object version. Retain the object key because a version ID alone lacks its location. For paths where upstream SHA-256 is missing, compare independently obtained trusted copies when available. Record the distinction between verified against publisher data and first observed locally.

## Handle a disagreement

1. Stop loading the affected artifact. Record the observed size, digest, revision and path.
2. Check whether a text pointer, a partial transfer, line-ending conversion or accidental decompression changed the bytes.
3. Compare a second trusted copy or a prior verified version. Retain the suspect file separately for diagnosis.
4. Recompute the affected manifest on the recovered tree, then run the application fixture. Avoid replacing the trusted reference with a digest generated from an unexplained failure.

The [restore rehearsal](../../practicals/restore-lab/) includes an equal-size corruption. The example proves why checking only lengths or counting files cannot establish integrity.

## Try it locally

Hash each file locally with sha256sum, compare available upstream LFS hashes and store a signed manifest separately. Download a sample into an empty directory and recompute.

## What can go wrong

A checksum stored only alongside mutable objects can be replaced with them. Keep an independent copy and record missing upstream digests.

## Connections

[Repository snapshots](../../preservation/repository-snapshots/) · [Snapshot downloads](../../archive/)

[Further reading online](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Welcome.html)
