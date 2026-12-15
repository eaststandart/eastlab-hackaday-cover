# TechLab Hackaday

Open-source tools for preparing cover images for Hackaday projects.

The project grew out of a practical need: preparing clear, consistent project
covers from photographs of real hardware. The goal is to make the workflow
repeatable and accessible to other Hackaday authors.

## Project status

**Early development.** The five-photo cover builder has been separated into a
reusable Python package and uses a YAML configuration. The repository currently
contains the five source photographs used by the example configuration and
the shared background image `assets/background/bkg.jpg`.

The generated 1950×700 image was visually compared with the previous
finished cover. The five photo panels, crops, central band, background, and
diagonal separators show no visible discrepancies. This was a visual review,
not a pixel-by-pixel image-diff or SSIM measurement.

The project is not yet a general-purpose editor. The example configuration
documents one established diagonal-panel layout.

## Repository structure

- `src/hackaday_cover/` — reusable image-processing package.
- `scripts/` — command-line entry points.
- `config/` — YAML configurations for individual covers.
- `assets/source/` — the five source photographs used by the current example.
- `assets/background/` — the shared background image used by the example.
- `output/` — generated images.
- `experiments/legacy/` — preserved standalone experiments from the original
  workflow; not part of the supported build command.
- `tests/` — automated checks.
- `docs/` — architecture notes.
- `.github/workflows/` — manually triggered GitHub Actions.

## Requirements

- Python 3.12
- Pillow
- PyYAML

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Building a cover

The repository includes the five photographs and background referenced by
`config/example-cover.yml`.

Run from the repository root:

```bash
python scripts/build-cover.py
```

To select another configuration:

```bash
python scripts/build-cover.py --config config/my-cover.yml
```

The example configuration writes:

```text
output/hackaday-cover-1950x700.png
```

To use your own materials, place the photographs and optional background in
the repository (or update their paths in your YAML file), then edit a copy of
`config/example-cover.yml`. The configuration defines output dimensions,
panel geometry, photo paths and centering, background mode, and image
adjustments.

## Background modes

The `background.mode` setting supports two modes:

- `image` — uses one shared image for the upper and lower areas. The central
  strip containing the project photographs is preserved. Configure
  `path`, `centering`, `blur_radius`, `brightness`, `color`, and
  `divider` in YAML.
- `blurred_photo` — fills the upper and lower areas with a blurred, darkened
  extension of each corresponding project photograph. This mode uses
  `blur_radius` and `brightness`.

The central photo band is assembled independently of the shared background.
The shared-image mode then fills only the upper and lower masked areas and
restores the diagonal separators.

## Tests

Run the standard-library tests from the repository root:

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```

The suite now includes:

- panel-boundary endpoint and midpoint calculations;
- upper and lower background masks, preservation of the central strip, and
  restoration of the diagonal divider;
- successful five-panel rendering with a check of the output dimensions and
  representative pixels from every panel;
- missing photo and background paths;
- YAML parsing errors and rejection of non-mapping configuration documents.

The integration tests create temporary synthetic images and do not modify the
repository's source photographs or generated cover.

## GitHub Actions

`hackaday-cover.yml` runs manually from the Actions tab. It installs the
project dependencies, runs the tests, builds the example cover, checks that
the output is 1950×700, and uploads the source images and generated cover as
artifacts.

The workflow has read-only repository permissions. It does not commit generated
files or replace source images. It was run successfully on 15 December 2026 after
the expanded test suite was added. All test, build, output-verification, and
artifact-upload steps passed.

## Preserved experiments

The earlier `add-background.py`, `enhancement.py`, and `satellite.py`
scripts are preserved under `experiments/legacy/`. The background-replacement
logic is represented in the main package. The enhancement and satellite
algorithms remain separate experiments and have not been folded into the
builder. Their path constants refer to the former `_actions/hackaday-cover/`
layout, so the archived scripts are references, not directly runnable commands.

## Planned work

- Visual comparison with the original 1950×700 cover is complete; no visible
  discrepancies were found.
- The expanded automated test suite passed in the manually triggered GitHub Actions
  workflow on 15 December 2026. The build, output verification, and both artifact uploads
  also completed successfully.
- Document custom YAML configurations and prepare redistributable examples.
- Refactor the enhancement and satellite experiments into configurable tools
  before adding their dedicated workflows.
- Decide on a license and complete publication documentation.

Contributions and ideas are welcome as the project develops.
