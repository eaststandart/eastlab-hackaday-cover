# TechLab Hackaday

Open-source tools for preparing cover images for Hackaday projects.

The project grew out of a practical need: preparing clear, consistent project covers from photographs of real hardware. The goal is to make the workflow repeatable and accessible to other Hackaday authors.

## Project status

**Early development.** The first scripts are being migrated from a working, project-specific workflow. They are not yet a general-purpose tool: some image dimensions, panel geometry, and input filenames are specific to the original cover layout.

The migration preserves the existing processing logic first. General configuration, reusable layouts, sample assets, and documented GitHub Actions workflows will be added in subsequent steps.

## Current modules

Located in `_actions/hackaday-cover/build/`:

- `build-cover.py` — assembles a five-photo, diagonal-panel cover at 1950 × 700.
- `add-background.py` — replaces the upper and lower background areas while preserving the central photo strip.
- `enhancement.py` — creates experimental color and background enhancement variants.
- `satellite.py` — creates experimental variants for processing an individual project photograph.

## Requirements

- Python 3.12
- Pillow

Install the image dependency:

```bash
python -m pip install Pillow
```

## Important

The current scripts expect a specific directory and input-file layout under `_actions/hackaday-cover/assets/`. Project-specific photographs and backgrounds have intentionally not been copied into this public repository.

Do not run the scripts until the required input assets have been added and the configuration has been generalized.

## Planned direction

- Make input images and output locations configurable.
- Separate reusable processing logic from one project's layout and assets.
- Provide reusable cover layouts and composition options.
- Add safe, manually triggered GitHub Actions workflows that do not overwrite source images.
- Include sample assets that can be redistributed openly.
- Document image-processing choices and limitations.

Contributions and ideas are welcome as the project develops.
