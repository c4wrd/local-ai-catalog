---
title: "Integrity checks"
---
A file digest verifies exact bytes when compared against a trusted manifest. Multipart ETags are unsuitable as general SHA-256 values.

## Try it locally

Hash each file locally with sha256sum, compare available upstream LFS hashes and store a signed manifest separately. Download a sample into an empty directory and recompute.

## What can go wrong

A checksum stored only alongside mutable objects can be replaced with them. Keep an independent copy and record missing upstream digests.

[Technical reference](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Welcome.html)
