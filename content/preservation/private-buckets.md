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

## Verify recovery permissions with a read-only operation

After an authorized archive already exists, inspect one known object with the intended recovery credentials. The example requires a configured AWS CLI and reads metadata only. Use an actual object key from the private manifest. Do not paste credentials into example documents or a public repository.

```bash
aws s3api head-object --bucket "$bucket" --key "$object_key" \
  --query '{bytes:ContentLength,version:VersionId,storage:StorageClass,restore:Restore,encryption:ServerSideEncryption}'
```

Compare the returned length and version with the manifest. A missing storage-class field can indicate the default class. An archived object may have metadata available even when its contents require a restoration request. A successful metadata lookup is not proof that the recovery user can decrypt and read the object body. Check a permitted small fixture using the normal restore procedure and verify the bytes independently.

## Keep the public and private records separate

The Atlas acquisition export contains public repository paths and proposed storage prefixes. A private operational manifest also needs actual account and region information, destination keys and version IDs, verification dates, approval evidence and recovery contacts. Keep the latter outside the public site. A plain prefix in a JSON file creates no access control on its own.

Review lifecycle settings for noncurrent versions. A bucket can have versioning enabled and still permanently expire earlier versions on a schedule. Check that any automatic expiry is compatible with the promised rollback window.

## Try it locally

Use a key prefix such as models/owner/name/commit/file. Enable versioning and record version IDs. Test a read-only restore using a separate authorized identity.

## What can go wrong

A disabled KMS key can strand encrypted objects. Document key recovery and protect it independently of bucket administration.

## Connections

[S3 storage classes](../../preservation/s3-storage-classes/) · [Disaster recovery](../../preservation/disaster-recovery/)

[Further reading online](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Welcome.html)
