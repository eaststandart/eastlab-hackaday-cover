[![GitHub Pages Status](https://img.shields.io/badge/Сайт-работает-success.svg?style=flat-square)](https://eaststandart.github.io/)
[![Hackaday](https://img.shields.io/badge/Hackaday-профиль-orange?style=flat-square)](https://hackaday.io/eaststandart)
[![Лицензия проекта](https://img.shields.io/github/license/eaststandart/techlab-hackaday-cover?label=Лицензия&style=flat-square&color=teal)](LICENSE)

---

<h1 align="center">
    TechLab Hackaday Cover
</h1>

<p align="center">
    <i>Open-source tools for preparing cover images for Hackaday projects.</i>
</p>

[Русский](README.md) | [English](README.en.md)

The project grew out of a practical need: preparing clear, consistent project covers from photographs of real hardware. The goal is to make the workflow repeatable and accessible to other Hackaday authors.

### Project status

**Early development.** The five-photo cover builder has been separated into a reusable Python package and uses a YAML configuration. The repository currently contains the five source photographs used by the example configuration and the shared background image `assets/background/bkg.jpg`.

The generated 1950×700 image was visually compared with the previous finished cover. The five photo panels, crops, central band, background, and diagonal separators show no visible discrepancies. This was a visual review, not a pixel-by-pixel image-diff or SSIM measurement.

A separate demonstration tool shows the possibility of applying additional processing to an already generated cover. It is not part of the standard build process and never overwrites the source image. The project is not yet a general-purpose editor; the example configuration documents one established diagonal-panel layout.

### Repository structure

<pre>
[techlab-hackaday-cover]
├── 📂 <a href=".github/workflows/">.github/workflows/</a>       # GitHub Actions workflows
├── 📂 <a href="assets/">assets/</a>
│   ├── 📂 <a href="assets/source/">source/</a>                 # Source photographs used to build covers
│   ├── 📂 <a href="assets/background/">background/</a>           # Background images
│   └── 📂 <a href="assets/reference/">reference/</a>             # References, working materials, and image sources
├── 📂 <a href="config/">config/</a>                             # Main YAML configurations
├── 📂 <a href="docs/">docs/</a>                                 # Technical documentation
├── 📂 <a href="examples/configs/">examples/configs/</a>           # Example YAML configurations
├── 📂 <a href="experiments/legacy/">experiments/legacy/</a>         # Archived experimental scripts
├── 📂 <a href="output/">output/</a>                             # Build and processing results
├── 📂 <a href="scripts/">scripts/</a>                           # Build and processing entry-point scripts
├── 📂 <a href="src/hackaday_cover/">src/hackaday_cover/</a>         # Python package source code
├── 📂 <a href="tests/">tests/</a>                               # Automated tests
├── 📄 <a href="README.md">README.md</a>                         # Main documentation in Russian
├── 📄 <a href="README.en.md">README.en.md</a>                   # Documentation in English
├── 📄 <a href="LICENSE">LICENSE</a>                             # Project license
└── 📄 <a href="requirements.txt">requirements.txt</a>             # Python dependencies
</pre>

#### Directory purposes

* **`.github/workflows/`** — GitHub Actions workflows. `hackaday-cover.yml` installs dependencies, runs tests, builds the cover, verifies the output, and publishes the generated image to the repository when it has changed.
* **`assets/source/`** — Source photographs used as panels when building a cover.
* **`assets/background/`** — Background images referenced by cover configurations.
* **`assets/reference/`** — Visual references, working materials, and intermediate images. These are not inputs to the standard build unless explicitly referenced in a configuration.
* **`config/`** — Main YAML configurations: the cover-build example and a separate configuration for the demonstration enhancement tool.
* **`docs/`** — Documentation describing the available YAML configuration options and structure.
* **`examples/configs/`** — Reusable YAML configuration examples. Image paths are placeholders and must be replaced with paths to the user's own files.
* **`experiments/legacy/`** — Preserved scripts from individual experiments. They are not part of the standard build process.
* **`output/`** — Destination for generated covers and additional-processing results.
* **`scripts/`** — Executable entry points for building a cover and running the separate enhancement tool.
* **`src/hackaday_cover/`** — Python package source code for background preparation, photo layout, image building, and additional processing.
* **`tests/`** — Automated tests covering layout geometry, cover generation, and additional-processing functions.
### Requirements

- Python 3.12
- Pillow
- PyYAML

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

### Building a cover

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

#### Main settings

- `output` — output file name, format, and optimization.
- `photo_processing` — one simple switch: `true` applies the built-in photo correction; `false` keeps the source photo colors without that correction. The default is `true`, so older configurations continue to work.
- `canvas` and `layout` — output size, central photo-band height, and panel geometry. Layout coordinates use the reference canvas dimensions.
- `photos` — source image paths and crop positioning. Each photo is fitted to the required 16:9 panel format.
- `background` — background mode and its image adjustments.

See the [YAML configuration reference](docs/configuration.md) for the available keys, their behavior, units, and examples.

The photo correction is intentionally kept as one built-in preset rather than exposing every filter parameter. This keeps ordinary cover configuration manageable while allowing the complete correction to be switched off.

### Background modes

The `background.mode` setting supports two modes:

- `image` — uses one shared image for the upper and lower areas. The central strip containing the project photographs is preserved. Configure `path`, `centering`, `blur_radius`, `brightness`, `color`, and `divider` in YAML. In this mode, `blur_radius` and divider width are measured in output pixels.
- `blurred_photo` — fills the upper and lower areas with a blurred extension of each corresponding project photograph. This mode uses `blur_radius` and `brightness`; blur radius is scaled from the reference canvas.

The central photo band is assembled independently of the shared background. The shared-image mode then fills only the upper and lower masked areas and restores the diagonal separators.

### Demonstration of additional color treatment

The repository also demonstrates the possibility of applying additional processing to an already generated cover. The separate experimental `enhancement` tool takes a finished image and creates alternative color-treatment versions. It is not part of the standard build process and is not required to prepare a cover.

The tool can be run separately from the repository root:

```bash
python scripts/enhance-cover.py
```

By default, `config/enhancement.yml` reads `output/hackaday-cover-1950x700.png` and writes two processed versions and a comparison image to `output/enhancement/`. The source cover is not overwritten. The `shelf-vivid` and `shelf-vivid-plus` presets demonstrate possible treatments; they are not recommended defaults or approved production settings.

The main cover YAML configuration also contains the declarations `modules.satellite.enabled: false` and `modules.enhancement.enabled: false`. They illustrate how additional modules could be represented in the configuration, but the builder does not execute these settings. The `enhancement` tool remains a separate demonstration of optional additional processing; `satellite.py` remains an untouched archived experiment.

### Tests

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

### GitHub Actions

`hackaday-cover.yml` runs manually from the Actions tab. It installs the project dependencies, runs the tests, builds the example cover, checks that the output is 1950×700, commits the generated PNG to `main` when it has changed, and uploads the source images and generated cover as artifacts.

The workflow has `contents: write` permission because it publishes the generated cover to the repository. It does not replace the source photographs. The workflow was run successfully on 15 December 2026 after the expanded test suite was added. All test, build, output-verification, Git publication, and artifact-upload steps passed.

### Preserved experiments

The earlier `add-background.py`, `enhancement.py`, and `satellite.py` scripts remain preserved under `experiments/legacy/`. The background-replacement logic is represented in the main package. The optional enhancement module reuses the color-treatment algorithm from the legacy experiment, with paths and geometry taken from YAML rather than fixed constants. It remains separate from the main builder. `satellite.py` is still an archived experiment tied to one particular photograph and its manually drawn mask; it has not been modified or integrated.

### ⚖️ Licensing and rights

The original source code, documentation, configuration files, and other original materials in this repository are distributed under the [LICENSE](LICENSE) (CC BY 4.0).

Users are free to use the project tools to create their own Hackaday covers, including covers made from their own photographs. Each user is responsible for ensuring that they have the necessary rights to the images and other source materials they use.

The TechLab photographs included in this repository are provided solely as examples to demonstrate how the tools work. They are not provided for use in other users' projects and are not licensed under CC BY 4.0.

Third-party photographs, images, fonts, and other materials remain subject to the rights and license terms of their respective owners and are not relicensed by this repository.

Please read the [LICENSE](LICENSE) before copying or adapting the project's materials.

### Planned work

Open tasks, reviews, and the remaining work sequence are tracked in [Issue #1](https://github.com/eaststandart/techlab-hackaday-cover/issues/1).

### 🤝 Co-authorship and contributions

We welcome collaboration and contributions to the project. Bug reports, suggestions for improving the tools and documentation, ideas for new features, and reusable configuration examples that may help other users are all welcome.

You can describe an issue or proposal in [Issues](https://github.com/eaststandart/techlab-hackaday-cover/issues), or suggest a change through a [Pull Request](https://github.com/eaststandart/techlab-hackaday-cover/pulls).

If you use the project tools to create your own covers and find ways to make the workflow more convenient or reliable, we would be glad to hear about your experience.

Contributions and ideas are welcome as the project develops.
