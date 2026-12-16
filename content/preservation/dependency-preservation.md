---
title: "Dependency preservation"
---
A working model depends on runtime wheels, native libraries, system packages and sometimes a specific accelerator driver. A Python lock alone cannot reconstruct the machine.

## Prepare a disconnected installation

A wheel is a built Python package. Its filename encodes supported interpreters, application binary interfaces and platforms. A Linux x86 wheel for CPython 3.12 may be unusable on macOS or on another Python release. Prepare one bundle per operating system, architecture and accelerator stack using a matching clean environment.

The following Linux example assumes the online environment already runs the workload. Review the frozen file for private URLs, credentials and editable local paths before archiving it.

```bash
python -VV > python-version.txt
python -m pip freeze > resolved.txt
python -m pip download --only-binary=:all: -d wheels -r resolved.txt
sha256sum wheels/* > wheels.sha256
```

If a dependency lacks a binary distribution, build a wheel on a compatible host and test it. Include the correct vendor package source for special accelerator builds when preparing the bundle. Keep the installer, OS packages and required drivers separately where licensing permits.

## Prove it works

```bash
sha256sum -c wheels.sha256
python -m venv restored
restored/bin/python -m pip install --no-index --find-links wheels -r resolved.txt
restored/bin/python -m pip check
```

Run the actual model fixture from a fresh home directory with network disabled. A successful import cannot establish that a native kernel loads or a tokenizer finds its dictionary. Record the final runtime versions and observed output.

## Preserve more than the Python package list

For a GPU service, collect device model, driver version, system libraries, Python version, package versions and the actual compiled extension files permitted by their licenses. A wheel can bundle a user-space runtime while still requiring a compatible system driver. For a CPU service, record the required instruction set. An executable optimized for one desktop can fail on an older recovery machine before opening the first model file.

Separate a **build kit** from a **run kit**. A build kit includes compiler versions, headers, source archives, patches and commands. A run kit includes the tested executable, its shared libraries, configuration and model files. If the run kit cannot be rebuilt from the preserved build kit, explicitly record the dependency on the original binary.

## Look for implicit downloads

Create a disposable user environment with an empty model cache and a separate package cache. Run each exercised capability with outbound networking disabled. Search for errors mentioning vocabularies, tokenizers, OCR language packs, fonts, voice dictionaries, model indexes, optional encoders and dynamic libraries. Check a second request too. Some applications load secondary components only when a particular input type appears.

A common failure is an image reader that starts successfully for text and only then tries to fetch a vision projector. Another is speech software that needs a language-specific pronunciation resource. Keep one fixture per modality. Save the exact test commands and observed results next to the environment manifest. A single successful program startup cannot establish offline operation.

## Try it locally

Record OS and architecture, run pip freeze and build a wheelhouse on each target platform. Restore in a fresh environment using pip install --no-index --find-links wheels -r requirements.txt.

## What can go wrong

Source distributions may need compilers unavailable offline. Test installation on a clean machine and preserve build prerequisites.

## Connections

[Repository snapshots](../../preservation/repository-snapshots/) · [Disaster recovery](../../preservation/disaster-recovery/)

[Further reading online](https://huggingface.co/docs/huggingface_hub/en/guides/download)
