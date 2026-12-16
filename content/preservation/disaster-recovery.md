---
title: "Disaster recovery"
---
A preservation set succeeds when a clean machine can reproduce a useful result. Define recovery time and acceptable data loss before choosing storage tiers.

## Write a recovery target

A recovery time objective measures how long a service may be unavailable. A recovery point objective measures how much recent state may be lost. For a frozen model, preserving a particular immutable revision matters more than a daily backup interval. For a local search service, document updates and access controls can change hourly.

At a sustained 100 megabits per second, moving 100 decimal GB takes at least 8,000 seconds, roughly 2 hours 13 minutes. Archive retrieval, checksum verification, installation and model loading add time. A two-hour target cannot be met by that transfer alone. Keep a small runnable baseline closer to the operator.

## Rehearse from a blank machine

1. Identify a manifest using a copy outside the primary storage account. Record start time and selected object versions.
2. Restore the runtime and the smallest complete checkpoint first. Verify digests before loading any executable or serialized object.
3. Create a new environment with no prior model cache. Disconnect the network and render a saved test prompt. Compare token IDs and the expected response property.
4. Rebuild any retrieval index with its original encoder and check known document IDs. Restore local access restrictions before allowing other users.
5. Record elapsed time, bytes transferred, missing assets and every manual workaround. Repeat the failed part after fixing the bundle.

If a required file is missing, keep the failed restore intact for diagnosis and recover a prior verified version into a separate directory.

## Try it locally

Quarterly, restore one small model and its runtime to a blank host. Verify hashes, disable network, run a fixed prompt and record elapsed time and generated tokens.

## What can go wrong

Versioning alone cannot address loss of the entire account. Maintain an independently controlled copy and rehearse restoring its credentials.

## Connections

[Dependency preservation](../../preservation/dependency-preservation/) · [Integrity checks](../../preservation/integrity-checks/)

[Further reading online](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Welcome.html)
