# TechLab Hackaday

Open-source tools for preparing cover images for Hackaday projects.

The project grew out of a practical need: preparing clear, consistent project covers from photographs of real hardware. The goal is to make the workflow repeatable and accessible to other Hackaday authors.

## Project status

**Early development.** The cover builder reads its layout, photo inputs, output settings, and background settings from YAML. The processing logic is based on the original project workflow.

The project is not yet a general-purpose tool. Some modules remain project-specific, and the sample configuration references photographs and a background image that are intentionally not included in this repository.

## Current modules

Located in `_actions/hackaday-cover/build/`:

- `build-cover.py` — assembles a diagonal-panel cover using a YAML configuration.
- `add-background.py` — original standalone background-processing script, retained for reference.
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
- background source, crop position, blur, brightness, and color.

Run the builder from the repository root:

```bash
python _actions/hackaday-cover/build/build-cover.py
```

To use another YAML file:

```bash
python _actions/hackaday-cover/build/build-cover.py --config config/my-cover.yml
```

## Background modes

The `background.mode` setting supports two modes:

- `image` — uses one shared image for the upper and lower areas. The central strip containing the project photographs is preserved. Set `background.path`, `centering`, `blur_radius`, `brightness`, and `color` in YAML. The example uses `assets/background/bkg.jpg`.
- `blurred_photo` — fills the upper and lower areas with a blurred, darkened extension of each corresponding project photograph. This mode uses `blur_radius` and `brightness`.

For the shared-image mode, the builder restores the diagonal separators over the background using the color and width in `background.divider`. The original photo-band geometry comes from the same `layout` and `canvas` settings as the main cover.

The separate `add-background.py` script has not been removed; the YAML-driven builder now contains the equivalent background stage, so the two scripts should not be run one after another.

## Input assets

The example configuration expects five photographs under `_actions/hackaday-cover/assets/source/` and a background image at `_actions/hackaday-cover/assets/background/bkg.jpg`. Those project-specific assets have intentionally not been copied into this public repository. Add your own files and adjust their paths in YAML before running the builder.

## Planned direction

- Generalize reusable cover layouts and composition options.
- Separate reusable processing logic from project-specific recipes.
- Add safe, manually triggered GitHub Actions workflows that produce artifacts without overwriting source images.
- Include sample assets that can be redistributed openly.
- Document image-processing choices and limitations.

Contributions and ideas are welcome as the project develops.
