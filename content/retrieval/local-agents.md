---
title: "Local agents"
---
A tool-using model proposes structured calls and an application decides whether to execute them. Tool results become further context.

## Try it locally

Start with a read-only function returning the title of a known document ID. Validate its arguments, cap calls at three and return a typed error on unknown IDs.

## What can go wrong

A generated path can escape a document collection. Resolve identifiers through a fixed mapping and require human approval for external effects.

[Technical reference](https://huggingface.co/docs/transformers/en/chat_extras)
