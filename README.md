# TechLab Hackaday

Open-source tools for preparing cover images for Hackaday projects.

The project grew out of a practical need: preparing clear, consistent project
covers from photographs of real hardware. The goal is to make the workflow
repeatable and accessible to other Hackaday authors.

## Project status

**Early development.** The five-panel cover builder now uses a reusable Python
package and a YAML configuration. Its current composition and image-processing
steps are based on the original TechLab workflow.

The project is not yet a general-purpose editor. The example configuration
documents one established diagonal-panel layout. Project-specific photographs
and backgrounds are intentionally not included.

## Repository structure

- `src/hackaday_cover/` — reusable image-processing package.
- `scripts/` — command-line entry points.
- `config/` — YAML configurations for individual covers.
- `assets/` — local source photographs and backgrounds.
- `output/` — generated images.
- `examples/` — example usage.
- `experiments/legacy/` — preserved standalone experiments from the original
  workflow; not part of the supported build command.
- `tests/` — automated checks.
- `docs/` — architecture notes.

## Requirements

- Python 3.12
- Pillow
- PyYAML

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Building a cover

1. Copy your photographs into `assets/source/`.
2. Put the shared background image into `assets/background/` if using
   `background.mode: image`.
3. Edit `config/example-cover.yml` or create your own YAML file.
4. Run from the repository root:

```bash
python scripts/build-cover.py
```

To select another configuration:

```bash
python scripts/build-cover.py --config config/my-cover.yml
```

The example expects five photographs named `01.jpg`, `02.webp` through
`05.webp`, and `assets/background/bkg.jpg`. Replace these paths and names
with your own files as needed.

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
PYTHONPATH=src python -m unittest discover -s tests
```

## Preserved experiments

The earlier `add-background.py`, `enhancement.py`, and `satellite.py`
scripts are preserved under `experiments/legacy/`. They contain
project-specific paths and assumptions, so they are retained as references
rather than presented as general-purpose commands.

## Next steps

- Verify the refactored builder against the original cover using the original
  local photographs and background.
- Generalize layouts and per-photo settings.
- Refactor the enhancement and satellite experiments into configurable tools.
- Add manually triggered GitHub Actions that produce downloadable artifacts
  without overwriting source images.
- Add redistributable demonstration assets and usage documentation.

Contributions and ideas are welcome as the project develops.
