---
title: "S3 storage classes"
---
Standard suits frequently loaded artifacts. Glacier Flexible Retrieval and Deep Archive require restoration delays. Keep the searchable inventory readily available.

## Build a cost worksheet

Use prices for the intended region, class and review date. Keep currency and billing units explicit. The explorer shows decimal GB for comparison with downloads and divides bytes by 2³⁰ for its optional GiB rate field. Convert the quoted price to matching units first. A terabyte of decimal file sizes is about 931.3 GiB.

For a simple annual estimate, multiply average billable capacity by monthly storage rate and twelve. Add object operations, transitions, retrieval volume, temporary restored copies, outbound transfer and any applicable minimum-duration costs. Include retained historical versions. A second replica has its own storage and transfer charges.

## Compare two hypothetical offers

These figures illustrate arithmetic and are not AWS prices. Assume 1,000 billable units. At $0.020 per unit-month, warm storage costs $240 per year. At $0.004, cold storage costs $48. If each full restore adds $55 relative to warm storage, three restores cost $213 total and four cost $268. The fourth restore reverses the apparent saving.

Keep the manifest, recovery instructions and a small reference model immediately accessible. Put reproducible bulk variants on colder tiers only if the restoration delay fits the recovery target. Measure access frequency before automating transitions. Thousands of tiny tokenizer assets may have different billing economics from a handful of multi-gigabyte weight shards.

## Try it locally

Estimate monthly cost using stored billable units times regional price, then add requests, retrieval, transfer and minimum-duration charges. Compare a full annual restore with keeping a second warm copy.

## What can go wrong

Transitions can impose minimum billable sizes and durations. Group small immutable files only when the restore procedure can verify each member.

## Connections

[Private buckets](../../preservation/private-buckets/) · [Disaster recovery](../../preservation/disaster-recovery/)

[Further reading online](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Welcome.html)
