---
title: "License review"
---
Weight access, code licensing, training data and downstream distribution can have separate terms. A public download link alone does not establish permission.

## Create a decision record

Begin with the exact repository and commit. Save the model card, named license files, any linked terms and the date you reviewed them. A machine-readable license tag is a discovery aid. It may describe one component of a larger distribution. Check whether an adapter relies on a base with separate terms and whether a voice pack or tokenizer has its own conditions.

| Question | Evidence to retain |
| --- | --- |
| Who may obtain the files? | Access conditions and authorized organization |
| Where may copies reside? | Storage, access and jurisdiction provisions if applicable |
| What may the team do? | Clauses covering local inference, training and modification |
| What may leave the team? | Redistribution, attribution, notice and derivative terms |
| What remains unresolved? | Named reviewer, question and next review date |

Consider a public adapter with permissive terms and a gated base. A colleague may be able to receive the adapter while needing separate approval for the parent. Merging embeds base weights into a new artifact, so record a new decision for that merged distribution. A private bucket alone cannot settle these rights.

Keep personal acceptance records and private contracts in a restricted system. The public inventory needs only a review status and an appropriate public reference. If the governing text is missing or conflicts with the card, mark the item unresolved before making a preservation recommendation.

## Try it locally

Record the model card, license text, access conditions and date with each revision. Track the base license separately for adapters and conversions.

## What can go wrong

Missing or custom terms warrant review before copying. Avoid including private tokens or account-specific acceptance records in public inventories.

## Connections

[Private buckets](../../preservation/private-buckets/) · [Snapshot downloads](../../archive/)

[Further reading online](https://huggingface.co/docs/huggingface_hub/en/guides/download)
