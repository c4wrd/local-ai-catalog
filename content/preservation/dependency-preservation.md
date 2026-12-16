---
title: "Dependency preservation"
---
A working model depends on runtime wheels, native libraries, system packages and sometimes a specific accelerator driver. A Python lock alone cannot reconstruct the machine.

## Try it locally

Record OS and architecture, run pip freeze and build a wheelhouse on each target platform. Restore in a fresh environment using pip install --no-index --find-links wheels -r requirements.txt.

## What can go wrong

Source distributions may need compilers unavailable offline. Test installation on a clean machine and preserve build prerequisites.

[Technical reference](https://huggingface.co/docs/huggingface_hub/en/guides/download)
