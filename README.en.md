# TechLab Hackaday Cover

[Русский](README.md) | [English](README.en.md)

[![GitHub Pages Status](https://img.shields.io/badge/Сайт-работает-success.svg?style=flat-square)](https://eaststandart.github.io/)
[![Hackaday](https://img.shields.io/badge/Hackaday-профиль-orange?style=flat-square)](https://hackaday.io/eaststandart)
[![Лицензия проекта](https://img.shields.io/github/license/eaststandart/techlab-hackaday-cover?label=Лицензия&style=flat-square&color=teal)](LICENSE)

Open-source tools for preparing cover images for Hackaday projects.

The project grew out of a practical need: preparing clear, consistent project covers from photographs of real hardware. The goal is to make the workflow repeatable and accessible to other Hackaday authors.

## Project status

**Early development.** The five-photo cover builder has been separated into a reusable Python package and uses a YAML configuration. The repository currently contains the five source photographs used by the example configuration and the shared background image `assets/background/bkg.jpg`.

The generated 1950×700 image was visually compared with the previous finished cover. The five photo panels, crops, central band, background, and diagonal separators show no visible discrepancies. This was a visual review, not a pixel-by-pixel image-diff or SSIM measurement.

An optional vivid color-treatment tool is available separately from the main builder. It creates alternative versions of an existing cover and never overwrites the original image. Output names include the canvas dimensions, the `enhancement` marker, and the selected preset.

The optional enhancement command is available separately from the main builder. The project is not yet a general-purpose editor; the example configuration documents one established diagonal-panel layout.

## Repository structure

- `src/hackaday_cover/` — reusable image-processing package, including the optional enhancement module.
- `scripts/` — command-line entry points for building and optionally enhancing a cover.
- `config/` — YAML configurations for individual covers and optional processing.
- `assets/source/` — the five source photographs used by the current example.
- `assets/background/` — background images used by the example and retained source variants.
- `output/` — generated images.
- `experiments/legacy/` — preserved standalone experiments from the original workflow; not part of the main build command.
- `tests/` — automated checks.
- `docs/` — architecture and YAML configuration notes.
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

The repository includes the five photographs and background referenced by `config/example-cover.yml`.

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

To create another cover, copy `config/example-cover.yml`, change the image paths and any composition settings you need, then pass the new file with `--config`. Paths in the YAML configuration are relative to the repository root.

### Main settings

- `output` — output file name, format, and optimization.
- `photo_processing` — one simple switch: `true` applies the built-in photo correction; `false` keeps the source photo colors without that correction. The default is `true`, so older configurations continue to work.
- `canvas` and `layout` — output size, central photo-band height, and panel geometry. Layout coordinates use the reference canvas dimensions.
- `photos` — source image paths and crop positioning. Each photo is fitted to the required 16:9 panel format.
- `background` — background mode and its image adjustments.

See the [YAML configuration reference](docs/configuration.md) for the available keys, their behavior, units, and examples.

The photo correction is intentionally kept as one built-in preset rather than exposing every filter parameter. This keeps ordinary cover configuration manageable while allowing the complete correction to be switched off.

## Background modes

The `background.mode` setting supports two modes:

- `image` — uses one shared image for the upper and lower areas. The central strip containing the project photographs is preserved. Configure `path`, `centering`, `blur_radius`, `brightness`, `color`, and `divider` in YAML. In this mode, `blur_radius` and divider width are measured in output pixels.
- `blurred_photo` — fills the upper and lower areas with a blurred extension of each corresponding project photograph. This mode uses `blur_radius` and `brightness`; blur radius is scaled from the reference canvas.

The central photo band is assembled independently of the shared background. The shared-image mode then fills only the upper and lower masked areas and restores the diagonal separators.

## Optional color treatment

The enhancement tool is independent of the main cover builder. It takes an already generated cover and the shared background specified by the cover YAML, then creates one or more vivid alternatives.

Run it from the repository root:

```bash
python scripts/enhance-cover.py
```

The default `config/enhancement.yml` reads `output/hackaday-cover-1950x700.png` and writes the two presets plus a comparison sheet to `output/enhancement/`. Example names are `hackaday-cover-1950x700-enhancement-shelf-vivid.png`, `hackaday-cover-1950x700-enhancement-shelf-vivid-plus.png`, and `hackaday-cover-1950x700-enhancement-comparison.jpg`. The source cover is not overwritten. To select a different input cover, change the `source` and `cover_config` paths in the enhancement YAML.

Available presets:

- `shelf-vivid` — stronger color and brightness adjustment.
- `shelf-vivid-plus` — a more pronounced version of the same treatment.

These are deliberately optional treatments, not a new default. Inspect the comparison image before using either result.

The main cover YAML also contains a `modules` section with `satellite` and `enhancement` declarations, both set to `enabled: false`. These are reserved extension points for discussion only: the builder does not execute them. The enhancement command remains separate, and the legacy `satellite.py` script is not changed.

## Tests

Run the standard-library tests from the repository root:

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```

The suite includes:

- panel-boundary endpoint and midpoint calculations;
- upper and lower background masks, preservation of the central strip, and restoration of the diagonal divider;
- successful five-panel rendering with a check of the output dimensions and representative pixels from every panel;
- enabling and disabling photo correction;
- rejection of invalid `photo_processing` values;
- missing photo and background paths;
- YAML parsing errors and rejection of non-mapping configuration documents;
- enhancement masks, layout validation, output dimensions, missing inputs, and protection of the original cover from modification.

The integration tests create temporary synthetic images and do not modify the repository's source photographs or generated cover.

## GitHub Actions

`hackaday-cover.yml` runs manually from the Actions tab. It installs the project dependencies, runs the tests, builds the example cover, checks that the output is 1950×700, commits the generated PNG to `main` when it has changed, and uploads the source images and generated cover as artifacts.

The workflow has `contents: write` permission because it publishes the generated cover to the repository. It does not replace the source photographs. The workflow was run successfully on 15 December 2026 after the expanded test suite was added. All test, build, output-verification, Git publication, and artifact-upload steps passed.

## Preserved experiments

The earlier `add-background.py`, `enhancement.py`, and `satellite.py` scripts remain preserved under `experiments/legacy/`. The background-replacement logic is represented in the main package. The optional enhancement module reuses the color-treatment algorithm from the legacy experiment, with paths and geometry taken from YAML rather than fixed constants. It remains separate from the main builder. `satellite.py` is still an archived experiment tied to one particular photograph and its manually drawn mask; it has not been modified or integrated.

## ⚖️ Licensing and rights

The original source code, documentation, configuration files, and other original materials in this repository are distributed under the [LICENSE](LICENSE) (CC BY 4.0).

Users are free to use the project tools to create their own Hackaday covers, including covers made from their own photographs. Each user is responsible for ensuring that they have the necessary rights to the images and other source materials they use.

The TechLab photographs included in this repository are provided solely as examples to demonstrate how the tools work. They are not provided for use in other users' projects and are not licensed under CC BY 4.0.

Third-party photographs, images, fonts, and other materials remain subject to the rights and license terms of their respective owners and are not relicensed by this repository.

Please read the [LICENSE](LICENSE) before copying or adapting the project's materials.

## Planned work

- Visual comparison with the original 1950×700 cover is complete; no visible discrepancies were found.
- The expanded automated test suite passed in the manually triggered GitHub Actions workflow on 15 December 2026. The build, output verification, Git publication, and both artifact uploads also completed successfully.
- The YAML configuration reference has been added. Prepare a small set of clearly documented, reusable example configurations without assuming that project-specific photographs are freely redistributable.
- Review the optional enhancement presets on additional cover images before treating them as general-purpose defaults.
- Keep `satellite.py` archived unless a separate reusable use case is identified.

## 🤝 Co-authorship and contributions

We welcome collaboration and contributions to the project. Bug reports, suggestions for improving the tools and documentation, ideas for new features, and reusable configuration examples that may help other users are all welcome.

You can describe an issue or proposal in [Issues](https://github.com/eaststandart/techlab-hackaday-cover/issues), or suggest a change through a [Pull Request](https://github.com/eaststandart/techlab-hackaday-cover/pulls).

If you use the project tools to create your own covers and find ways to make the workflow more convenient or reliable, we would be glad to hear about your experience.

Contributions and ideas are welcome as the project develops.
