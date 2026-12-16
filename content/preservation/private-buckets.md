---
title: "Private buckets"
---
Separate ingest, read and recovery roles. Block public access, enforce encrypted transport and select server-side encryption appropriate to the recovery plan.

## Organize access around restoration

A private model archive normally has three activities. An ingest process adds new immutable paths. Readers retrieve specific approved revisions. A recovery operator can access historical versions when the current object is damaged. Keep permissions aligned to prefixes and protect the ability to delete versions separately from ordinary writes.

For a repository owner/name at commit abc, place its relative tree under models/owner/name/abc/. Maintain an inventory outside the tree listing key, version ID, byte size, checksum and storage class. Use full revisions in real keys. A friendly alias can point to a tested revision without replacing its files.

## Inspect an existing bucket

These AWS CLI queries are read-only. Run them only for a bucket you manage with an authorized profile. Replace the placeholder locally. They do not form part of the static site.

```bash
bucket=your-private-archive
aws s3api get-public-access-block --bucket "$bucket"
aws s3api get-bucket-versioning --bucket "$bucket"
aws s3api get-bucket-encryption --bucket "$bucket"
aws s3api get-bucket-lifecycle-configuration --bucket "$bucket"
```

Review all four public-access flags, effective policies, versioning state and the encryption key. A missing lifecycle configuration means no bucket lifecycle rules were returned. An access-denied response means the check is inconclusive. If using customer-managed keys, rehearse decryption under the recovery role. Historical object versions cannot help if the necessary key is unavailable.

## Try it locally

Use a key prefix such as models/owner/name/commit/file. Enable versioning and record version IDs. Test a read-only restore using a separate authorized identity.

## What can go wrong

A disabled KMS key can strand encrypted objects. Document key recovery and protect it independently of bucket administration.

## Connections

[S3 storage classes](../../preservation/s3-storage-classes/) · [Disaster recovery](../../preservation/disaster-recovery/)

[Further reading online](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Welcome.html)
