# TechLab Hackaday

Open-source tools for preparing cover images for Hackaday projects.

The project grew out of a practical need: preparing clear, consistent project covers from photographs of real hardware. The goal is to make the workflow repeatable and accessible to other Hackaday authors.

## Project status

**Early development.** The first scripts were migrated from a working, project-specific workflow. The cover builder now reads its layout, photo inputs, output settings, and blurred-photo background settings from YAML. The processing logic remains based on the original implementation.

The project is not yet a general-purpose tool. Some modules remain project-specific, and the sample configuration references photographs that are intentionally not included in this repository.

## Current modules

Located in `_actions/hackaday-cover/build/`:

- `build-cover.py` — assembles a diagonal-panel cover using a YAML configuration.
- `add-background.py` — replaces the upper and lower background areas while preserving the central photo strip.
- `enhancement.py` — creates experimental color and background enhancement variants.
- `satellite.py` — creates experimental variants for processing an individual project photograph.

## Requirements

- Python 3.12
- Pillow
- PyYAML

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Building a cover

The example configuration is `config/example-cover.yml`. It documents the current five-photo, 1950 × 700 composition, including:

- output path, dimensions, and format;
- photo paths and crop centering;
- diagonal panel boundaries;
- central photo band and separator appearance;
- background mode, blur radius, and brightness.

Run the builder from the repository root:

```bash
python _actions/hackaday-cover/build/build-cover.py
```

To use another YAML file:

```bash
python _actions/hackaday-cover/build/build-cover.py --config config/my-cover.yml
```

### Background behavior

The current builder does not load a separate background image. It creates a blurred, darkened extension of each corresponding source photo to fill the areas above and below the sharp central photo band. This behavior is controlled by the `background` section in YAML.

The separate background-image workflow in `add-background.py` is a different processing stage and has not yet been integrated into the configurable builder.

## Input assets

The example configuration expects five photographs under `_actions/hackaday-cover/assets/source/`. Those project-specific photographs and backgrounds have intentionally not been copied into this public repository. Add your own images and adjust their paths in the YAML file before running the builder.

## Planned direction

- Generalize reusable cover layouts and composition options.
- Separate reusable processing logic from project-specific recipes.
- Make the background-image processing stage configurable.
- Add safe, manually triggered GitHub Actions workflows that produce artifacts without overwriting source images.
- Include sample assets that can be redistributed openly.
- Document image-processing choices and limitations.

Contributions and ideas are welcome as the project develops.
