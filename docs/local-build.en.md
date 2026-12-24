# Local build

The primary way to use this project is to run the manual **Hackaday Cover — Build** workflow from the GitHub Actions tab. The workflow installs dependencies, runs the tests, builds the cover, verifies the output PNG, and publishes it to the repository. No local Python or package installation is required for this workflow.

Use this guide if you want to run the builder on your own computer.

## Requirements

- Python 3.12.
- pip (normally installed with Python).

## Setup

Open a terminal in the repository root and install the dependencies:

```bash
python -m pip install -r docs/requirements.txt
```

The package list is in [requirements.txt](requirements.txt). The builder currently uses Pillow for image processing and PyYAML for reading YAML configuration files.

## Build a cover

Build with the default configuration:

```bash
python scripts/build-cover.py
```

To use another configuration:

```bash
python scripts/build-cover.py --config config/my-cover.yml
```

Image and output paths in YAML configuration files are resolved relative to the repository root. The builder creates the output directory when needed.

The example configuration writes:

```text
output/hackaday-cover-1950x700.png
```

Review the generated image before publishing it.

## Run tests

From the repository root:

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```

The tests use temporary synthetic images and should not modify the repository's source photographs or generated cover.

## Verification status

The dependency-installation, build, and test commands have been checked against the current project structure, CLI, and GitHub Actions workflow. The primary build and test workflow was successfully run on 15 December 2026 ([run #6](https://github.com/eaststandart/eastlab-hackaday-cover/actions/runs/49571672677)).

However, this guide has not been executed end to end in a separate clean environment outside GitHub Actions. Local reproducibility on an independent machine therefore remains unverified.

## Additional processing

The enhancement tool is a separate demonstration and is not part of the standard build. It is not required to create a cover. See the [YAML configuration reference](configuration.en.md) for its description.
