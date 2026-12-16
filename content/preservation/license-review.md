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

## Work through an archive review

Imagine three components in one local application. The inference engine has its own software license. The language model carries a separate weight agreement. A community adapter lists another license and points to that model as its base. The application's dependency graph is the correct unit of review because each component can have distinct duties.

Create one row per artifact and intended action. A team may have reviewed copying unmodified weights to private storage while leaving distribution of a merged model unresolved. A permitted internal archive does not by itself settle customer-facing deployment or sharing a recovery copy with a contractor.

| Item | Question to resolve before relying on it |
| --- | --- |
| Runtime binary | May this build and bundled third-party libraries be copied to the recovery host? |
| Base checkpoint | Which entity accepted the applicable terms and which uses were covered? |
| Adapter | Is the named base revision available and are modifications addressed? |
| Calibration or training examples | Can examples and derived outputs be retained for this purpose? |
| Evaluation fixture | Can a non-sensitive substitute exercise the same path? |

A license can be revised after a model release. Preserve the text or a permitted copy of the governing agreement from the time of acquisition with its source reference and review date. A public metadata snapshot cannot establish the terms accepted by a particular account. Have the appropriate reviewer resolve uncertain cases before moving them from research candidates into an operational collection.

## Try it locally

Record the model card, license text, access conditions and date with each revision. Track the base license separately for adapters and conversions.

## What can go wrong

Missing or custom terms warrant review before copying. Avoid including private tokens or account-specific acceptance records in public inventories.

## Connections

[Private buckets](../../preservation/private-buckets/) · [Snapshot downloads](../../archive/)

[Further reading online](https://huggingface.co/docs/huggingface_hub/en/guides/download)
