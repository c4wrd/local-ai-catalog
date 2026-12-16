---
title: Rehearse a restore before storing real weights
---
A directory can contain the right number of files and still be damaged. A second directory can match every listed digest and still lack an essential component. This exercise creates both failures, distinguishes them and repairs each in a disposable directory.

## Run the rehearsal

Save [restore_lab.py](../../files/examples/restore_lab.py) and [verify.py](../../files/examples/verify.py) in the same directory. Use standard Python 3.11 or later. The demo creates a tiny count model, copies the files under a temporary location, checks them and cleans up that location on exit. It never opens your own model directory or contacts a remote service.

```bash
python3 restore_lab.py
```

Expect a HASH MISMATCH and a MISSING line. These are intentional failures inside the demonstration. The final line should read **Recovered continuation: runs**. If the program exits with an assertion error, check the first failed expectation instead of interpreting the printed recovery text alone.

## Understand what was saved

This model is a very small version of the [first offline lab](../../start/). One file, vocab.json, contains the ordered words river, flows and runs. A second file, state/counts.json, contains a table. Row zero describes which word follows river. Column zero counts river itself, column one counts flows and column two counts runs.

| Input | river | flows | runs |
| --- | ---: | ---: | ---: |
| river | 0 | 1 | 2 |
| flows | 0 | 0 | 0 |
| runs | 0 | 0 | 0 |

The prediction chooses the largest count in the row for river. The answer depends on both the numbers and the order of vocabulary entries. A restored neural network has a similar contract between its embedding rows, output scores and tokenizer IDs.

Before copying anything, the script walks the reference directory and records the relative path, size and SHA-256 digest of each JSON file. These digests are generated from the known-good local fixture. They do not provide third-party publisher authentication. The reference files remain separate from every simulated failure.

## Incident 1 · A same-size change

The script alters the first row from [0, 1, 2] to [0, 2, 1] in the temporary copy. It deliberately keeps the same number of characters. A check of filenames and lengths would pass. The SHA-256 comparison fails. The model would prefer flows over runs if the damaged file were used.

A recovery operator should stop before executing a suspect model. The script restores the count table from the reference, confirms both hashes and only then proceeds. In a real incident identify which trusted object version provided the replacement. Keep the damaged copy separately if investigation requires it. Do not rewrite the manifest to bless the unexplained new bytes.

## Incident 2 · A perfect but incomplete manifest

Next, the script builds a directory containing the correct count table but no vocabulary. It constructs a manifest listing only the count table. The verifier reports one file verified and zero failures. That claim is true. The manifest never promised a vocabulary.

The application test fails when it tries to load the missing word list. The complete reference manifest reports the missing path. Restoring it makes both the byte check and the application check pass. This models an archive containing every selected diffusion weight but no scheduler, or a language adapter without the original parent.

## Replace the fixture with an operational acceptance test

| Layer | What to check | Evidence to retain |
| --- | --- | --- |
| Inventory | Files, sizes, versions and digests | Trusted manifest and verifier output |
| Runtime | Interpreter, package versions and native extensions | Environment description and offline startup log |
| Input processing | Token IDs, image dimensions or audio rate | Small reviewed synthetic input and expected representation |
| Model | Selected logits, class ranking or decoded result | Expected properties and numerical tolerances |
| Service | Actual request path, result and error handling | Local transcript and latency measurement |

When a model runs through a service, a direct Python check can pass while the service still points at an older checkpoint. Include the effective model identifier in a diagnostic response or service log. Keep a test that distinguishes the restored revision from a neighboring one.

## Define a useful recovery clock

Start the timer when the recovery operator receives the request, not when bytes begin transferring. Record when access is available, when the first verified file arrives, when installation ends, when the first good response appears and when the full workload passes. If the transfer takes 20 minutes but finding the correct tokenizer takes two hours, improving the dependency record is more valuable than buying a faster transfer tier.

For a true drill restore to a new directory or separate machine under a distinct identity with the intended permissions. The demonstration above uses a single machine and fabricated local files. It cannot validate AWS permissions, decryption keys, actual storage-tier delays or the authenticity of a publisher's release.

## Connections

[Integrity and verification](../../preservation/integrity-checks/) · [Candidate file budgets](../storage-plan/) · [Runtime preservation](../../preservation/dependency-preservation/) · [Recovery calculator](../calculators/#could-the-team-recover-in-time)
