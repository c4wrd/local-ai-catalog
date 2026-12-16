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

## Try it locally

Record OS and architecture, run pip freeze and build a wheelhouse on each target platform. Restore in a fresh environment using pip install --no-index --find-links wheels -r requirements.txt.

## What can go wrong

Source distributions may need compilers unavailable offline. Test installation on a clean machine and preserve build prerequisites.

## Connections

[Repository snapshots](../../preservation/repository-snapshots/) · [Disaster recovery](../../preservation/disaster-recovery/)

[Further reading online](https://huggingface.co/docs/huggingface_hub/en/guides/download)
