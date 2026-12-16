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

## Account for retrieval shape

Two teams may store the same number of bytes and incur very different charges. A single checkpoint in eight large shards uses a small number of operations. A dependency wheelhouse, tokenizer collection and experiment archive can contain thousands of small objects. Depending on class and region, per-object metadata, minimum billable sizes and request fees may matter more than raw file size.

Group immutable small assets only if the retrieval unit matches the use case. A compressed archive per runtime release can simplify restoring all dependencies at once. Placing every model and its dependencies into one enormous archive makes extracting one tokenizer expensive. Keep the manifest readable independently so an operator can decide what needs restoration before requesting bulk objects.

## Compare a warm baseline with a cold collection

Suppose the team needs basic chat and search within an hour but can wait a day for high-resolution media generation. Keep the compact chat model, encoder, tested runtime and service configuration on immediately accessible storage. Archive larger alternatives on a slower tier only after timing the retrieval process. The distinction is a service requirement. A model's popularity does not determine whether it belongs on the warm tier.

Run a scenario with two copies, one full annual restore and one small partial restore. Quote storage, request and transfer units separately and document any included allowances. The [recovery calculator](../../practicals/calculators/#could-the-team-recover-in-time) covers volume and sequential delay. Add actual request fees and minimum-duration charges to your local worksheet.

## Try it locally

Estimate monthly cost using stored billable units times regional price, then add requests, retrieval, transfer and minimum-duration charges. Compare a full annual restore with keeping a second warm copy.

## What can go wrong

Transitions can impose minimum billable sizes and durations. Group small immutable files only when the restore procedure can verify each member.

## Connections

[Private buckets](../../preservation/private-buckets/) · [Disaster recovery](../../preservation/disaster-recovery/)

[Further reading online](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Welcome.html)
