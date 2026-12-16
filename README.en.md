[![GitHub Pages Status](https://img.shields.io/badge/Website-online-success.svg?style=flat-square)](https://eaststandart.github.io/)
[![Hackaday](https://img.shields.io/badge/Hackaday-profile-orange?style=flat-square)](https://hackaday.io/eaststandart)
[![Project License](https://img.shields.io/github/license/eaststandart/techlab-hackaday-cover?label=License&style=flat-square&color=teal)](LICENSE)

<h1 align="center">
    TechLab Hackaday Cover
</h1>

<p align="center">
    <i>Open-source tool for creating cover images for Hackaday projects and profile backgrounds on Hackaday.io.</i>
</p>

[Русский](README.md) | [English](README.en.md)

The tool grew out of a practical need: creating clear, consistent project covers and profile backgrounds on [Hackaday.io](https://hackaday.io/) from photographs of real devices. A collage can do more than bring several photographs together: it can also show the sequence of stages involved in creating a project, from individual steps to the finished device. The tool aims to make the creation of these images reproducible and accessible to other [Hackaday.io](https://hackaday.io/) authors.

While looking for a suitable way to prepare covers, I found a [Photoshop template](https://hackaday.io/project/9865-hackadayio-cover-photo-template) published by [Daniel Frausto](https://hackaday.io/hacker/103071-daniel-frausto) on [Hackaday.io](https://hackaday.io/). It can be used to create covers, but requires photographs to be placed and positioned manually in the PSD file. I decided to automate this process to make cover creation simpler and reproducible.

### Project status

**The main cover builder is implemented and tested.** It is a reusable Python package that creates a cover from five photographs using a YAML configuration. The repository contains the five source photographs used by the example configuration, the shared background image `assets/background/bkg.jpg`, and an additional set of photographs preserved in `assets/source/main/`.

The generated 1950×700 image was visually compared with the previous finished cover. No visible differences were found in the five photo panels, cropping, central band, background, or diagonal separators. This was a visual review, not a pixel-by-pixel image comparison or an SSIM measurement.

A separate demonstration tool shows how additional processing can be applied to an already generated cover. It is not part of the standard build process and does not overwrite the source image. The project is not a general-purpose editor: the example configuration describes one implemented layout with diagonal panels.

### 📂 Repository structure

<pre>
[techlab-hackaday-cover]
├── 📂 <a href=".github/workflows/">.github/workflows/</a>              # GitHub Actions workflows
├── 📂 <a href="assets/">assets/</a>
│   ├── 📂 <a href="assets/source/">source/</a>                     # Source photographs used to build the cover
│   │   └── 📂 <a href="assets/source/main/">main/</a>                   # Preserved set of photographs
│   ├── 📂 <a href="assets/background/">background/</a>                 # Background images
│   └── 📂 <a href="assets/reference/">reference/</a>                  # References, working materials, and image sources
├── 📂 <a href="config/">config/</a>                         # Main YAML configurations
├── 📂 <a href="docs/">docs/</a>                           # Documentation and local setup
│   ├── 📄 <a href="docs/configuration.md">configuration.md</a>            # YAML configuration reference (RU)
│   ├── 📄 <a href="docs/configuration.en.md">configuration.en.md</a>         # YAML configuration reference (EN)
│   ├── 📄 <a href="docs/local-build.md">local-build.md</a>              # Local setup and build guide (RU)
│   ├── 📄 <a href="docs/local-build.en.md">local-build.en.md</a>           # Local setup and build guide (EN)
│   └── 📄 <a href="docs/requirements.txt">requirements.txt</a>            # Python dependencies
├── 📂 <a href="examples/configs/">examples/configs/</a>               # Example YAML configurations
├── 📂 <a href="experiments/legacy/">experiments/legacy/</a>             # Archived experimental scripts
├── 📂 <a href="output/">output/</a>                         # Build and processing results
├── 📂 <a href="scripts/">scripts/</a>                        # Build and processing entry-point scripts
├── 📂 <a href="src/hackaday_cover/">src/hackaday_cover/</a>             # Python package source code
├── 📂 <a href="tests/">tests/</a>                          # Automated tests
├── 📄 <a href="README.md">README.md</a>                       # Документация (RU)
├── 📄 <a href="README.en.md">README.en.md</a>                    # Документация (EN)
└── 📄 <a href="LICENSE">LICENSE</a>                         # Project license
</pre>

#### Directory purposes

* **`.github/workflows/`** — GitHub Actions workflows. The `hackaday-cover.yml` workflow installs dependencies, runs tests, builds the cover, verifies the result, and publishes the generated image to the repository when it has changed.
* **`assets/source/`** — Source photographs used as panels when building a cover. The current example configuration uses the five files directly in this directory; the preserved photograph set is stored in `assets/source/main/`.
* **`assets/background/`** — Background images referenced by cover configurations.
* **`assets/reference/`** — Visual references, working materials, and intermediate images. These are not inputs to the standard build unless explicitly referenced in a configuration.
* **`config/`** — Main YAML configurations: the cover-build example and a separate configuration for the additional-processing demonstration tool.
* **`docs/`** — YAML configuration references in Russian and English, local setup guides, and the Python dependency list.
* **`examples/configs/`** — Reusable YAML configuration examples. Image paths are placeholders and must be replaced with paths to the user's own files.
* **`experiments/legacy/`** — Preserved scripts from individual experiments. They are not part of the standard build process.
* **`output/`** — Destination for generated covers and additional-processing results.
* **`scripts/`** — Executable entry points for the main cover builder and the separate additional-processing tool.
* **`src/hackaday_cover/`** — Python package source code for background preparation, photo layout, image building, and additional processing.
* **`tests/`** — Automated tests covering layout geometry, cover generation, and additional-processing functions.

### Running the project

The primary workflow is **Hackaday Cover — Build**, launched manually from the GitHub Actions tab. It installs dependencies, runs tests, builds the cover, and publishes the generated PNG to the repository. No local setup is required for this workflow.

To build covers on your own computer, follow the [local setup and build guide](docs/local-build.en.md).

#### Main settings

- `output` — output file name, format, and optimization settings.
- `photo_processing` — a simple switch: `true` enables the built-in photo correction, while `false` preserves the source colors without that correction. The default is `true`, so existing configurations continue to work.
- `canvas` and `layout` — output image size, central photo-band height, and panel geometry. Layout coordinates are defined relative to the reference canvas.
- `photos` — source image paths and crop positioning. Each photo is fitted to the 16:9 panel format.
- `background` — background mode and image settings.

The [YAML configuration reference](docs/configuration.en.md) lists all available keys, their purposes, units, and examples.

Photo correction is intentionally implemented as one built-in preset rather than exposing individual filter parameters. This keeps ordinary cover configuration manageable while allowing the correction to be switched off completely.

### Background modes

The `background.mode` setting supports two modes:

- `image` — uses one shared image for the upper and lower areas. The central band containing the project photographs is preserved. The YAML settings are `path`, `centering`, `blur_radius`, `brightness`, `color`, and `divider`. In this mode, `blur_radius` and divider width are measured in output pixels.
- `blurred_photo` — fills the upper and lower areas with a blurred extension of the corresponding project photograph. It uses `blur_radius` and `brightness`; the blur radius is scaled relative to the reference canvas.

The central photo band is assembled independently of the shared background. The shared-image mode then fills only the upper and lower masked areas and restores the diagonal separators.

### Demonstration of additional color processing

The repository also demonstrates the possibility of applying additional processing to an already generated cover. A separate experimental tool, `enhancement`, takes a finished image and creates alternative color-treatment versions. It is not part of the standard build and is not required to prepare a cover.

The tool can be run separately from the repository root:

```bash
python scripts/enhance-cover.py
```

By default, `config/enhancement.yml` reads `output/hackaday-cover-1950x700.png` and writes two processed versions and a comparison image to `output/enhancement/`. The source cover is not overwritten. The `shelf-vivid` and `shelf-vivid-plus` presets demonstrate possible treatments; they are not recommended settings or approved variants.

The main YAML configuration also contains the declarations `modules.satellite.enabled: false` and `modules.enhancement.enabled: false`. They show how additional modules could be represented in the configuration, but the builder does not execute these settings. The `enhancement` tool remains a separate demonstration of additional processing; `satellite.py` remains an untouched archived experiment.

### Tests

Run the standard-library tests from the repository root:

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```

The test suite includes:

- panel-boundary endpoint and midpoint calculations;
- checks of the upper and lower background masks, preservation of the central band, and restoration of the diagonal separator;
- rendering an image from five panels, with checks of the output dimensions and representative pixels from each panel;
- enabling and disabling photo correction;
- rejection of invalid `photo_processing` values;
- checks for missing photo and background paths;
- handling YAML parsing errors and rejecting configuration documents that are not mappings;
- checks of additional-processing masks, layout geometry, output dimensions, missing inputs, and protection of the source cover from modification.

The integration tests create temporary synthetic images and do not modify the repository's source photographs or generated cover.

### GitHub Actions

The `hackaday-cover.yml` workflow is launched manually from the Actions tab. It installs the project dependencies, runs the tests, builds the example cover, checks that the output is 1950×700, adds the generated PNG to the `main` branch if the file has changed, and uploads the source images and finished cover as artifacts.

The workflow has `contents: write` permission because it publishes the generated cover to the repository. The source photographs are not replaced. On 15 December 2026, the workflow completed successfully after the source photographs had been updated (run [#7](https://github.com/eaststandart/techlab-hackaday-cover/actions/runs/49589778193)). The test, build, output-verification, Git publication, and artifact-upload steps all succeeded.

### Preserved experiments

The earlier `add-background.py`, `enhancement.py`, and `satellite.py` scripts are preserved in `experiments/legacy/`. The background-replacement logic has been moved into the main package. The `enhancement` tool reuses the color-treatment algorithm from the earlier experiment, but takes paths and geometry from YAML rather than fixed constants. It remains separate from the main builder. `satellite.py` is still an archived experiment tied to one specific photograph and a manually created mask; the script has not been modified or integrated into the builder.

### ⚖️ Licensing and rights

The original source code, documentation, configuration files, and other original materials in this repository are distributed under the [LICENSE](LICENSE) (CC BY 4.0).

Users are free to use the project tools to create their own Hackaday covers, including covers made from their own photographs. Each user is responsible for ensuring that they have the necessary rights to the images and other source materials they use.

The TechLab photographs included in this repository, along with images created from them, are provided solely as examples to demonstrate how the tools work. They are not provided for use in other users' projects and are not licensed under CC BY 4.0.

Third-party photographs, images, fonts, and other materials remain subject to the rights and license terms of their respective owners and are not relicensed by this repository.

Please read the [LICENSE](LICENSE) before copying or adapting the project's materials.

### 🤝 Co-authorship and contributions

We welcome collaboration and contributions to the project. Bug reports, suggestions for improving the tools and documentation, ideas for new features, and reusable configuration examples that may help other users are all welcome.

You can describe an issue or proposal in [Issues](https://github.com/eaststandart/techlab-hackaday-cover/issues), or suggest a change through a [Pull Request](https://github.com/eaststandart/techlab-hackaday-cover/pulls).

If you use the project tools to create your own covers and find ways to make the workflow more convenient or reliable, we would be glad to hear about your experience.

Contributions and ideas are welcome as the project develops.
