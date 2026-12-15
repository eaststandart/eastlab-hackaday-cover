# TechLab Hackaday

Open-source tools for preparing cover images for Hackaday projects.

The project grew out of a practical need: preparing clear, consistent project covers from photographs of real hardware. The goal is to make the workflow repeatable and accessible to other Hackaday authors.

## Project status

**Early development.** The five-photo cover builder has been separated into a reusable Python package and uses a YAML configuration. The repository currently contains the five source photographs used by the example configuration and the shared background image `assets/background/bkg.jpg`.

The generated 1950×700 image was visually compared with the previous finished cover. The five photo panels, crops, central band, background, and diagonal separators show no visible discrepancies. This was a visual review, not a pixel-by-pixel image-diff or SSIM measurement.

The project is not yet a general-purpose editor. The example configuration documents one established diagonal-panel layout.

## Repository structure

- `src/hackaday_cover/` — reusable image-processing package.
- `scripts/` — command-line entry points.
- `config/` — YAML configurations for individual covers.
- `assets/source/` — the five source photographs used by the current example.
- `assets/background/` — background images used by the example and retained source variants.
- `output/` — generated images.
- `experiments/legacy/` — preserved standalone experiments from the original workflow; not part of the supported build command.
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

## Tests

Run the standard-library tests from the repository root:

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```

The suite now includes:

- panel-boundary endpoint and midpoint calculations;
- upper and lower background masks, preservation of the central strip, and restoration of the diagonal divider;
- successful five-panel rendering with a check of the output dimensions and representative pixels from every panel;
- enabling and disabling photo correction;
- rejection of invalid `photo_processing` values;
- missing photo and background paths;
- YAML parsing errors and rejection of non-mapping configuration documents.

The integration tests create temporary synthetic images and do not modify the repository's source photographs or generated cover.

## GitHub Actions

`hackaday-cover.yml` runs manually from the Actions tab. It installs the project dependencies, runs the tests, builds the example cover, checks that the output is 1950×700, commits the generated PNG to `main` when it has changed, and uploads the source images and generated cover as artifacts.

The workflow has `contents: write` permission because it publishes the generated cover to the repository. It does not replace the source photographs. The workflow was run successfully on 15 December 2026 after the expanded test suite was added. All test, build, output-verification, Git publication, and artifact-upload steps passed.

## Preserved experiments

The earlier `add-background.py`, `enhancement.py`, and `satellite.py` scripts are preserved under `experiments/legacy/`. The background-replacement logic is represented in the main package. The enhancement and satellite algorithms remain separate experiments and have not been folded into the builder. Their path constants refer to the former `_actions/hackaday-cover/` layout, so the archived scripts are references, not directly runnable commands.

## Planned work

- Visual comparison with the original 1950×700 cover is complete; no visible discrepancies were found.
- The expanded automated test suite passed in the manually triggered GitHub Actions workflow on 15 December 2026. The build, output verification, Git publication, and both artifact uploads also completed successfully.
- The YAML configuration reference has been added. Prepare a small set of clearly documented, reusable example configurations without assuming that project-specific photographs are freely redistributable.
- Refactor the enhancement and satellite experiments into configurable tools before adding their dedicated workflows.
- Decide on a license and complete publication documentation.

Contributions and ideas are welcome as the project develops.
