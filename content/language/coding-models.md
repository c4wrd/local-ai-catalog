---
title: "Coding models"
---
Code models learn regularities in syntax and repository structure. Some support fill-in-the-middle with separate prefix, suffix and middle markers.

## Try it locally

Remove a function body from a small package. Offer its signature and callers as context. Run proposed completions in an isolated temporary environment with fixed tests and no credentials.

## What can go wrong

A passing visible test can conceal hard-coded values. Include empty input, boundary values and a withheld case.

[Technical reference](https://huggingface.co/docs/transformers/en/chat_templating)
