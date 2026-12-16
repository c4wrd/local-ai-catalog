---
title: "Private buckets"
---
Separate ingest, read and recovery roles. Block public access, enforce encrypted transport and select server-side encryption appropriate to the recovery plan.

## Try it locally

Use a key prefix such as models/owner/name/commit/file. Enable versioning and record version IDs. Test a read-only restore using a separate authorized identity.

## What can go wrong

A disabled KMS key can strand encrypted objects. Document key recovery and protect it independently of bucket administration.

[Technical reference](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Welcome.html)
