# YAML configuration

For dependency installation, local execution, and test commands, see the [local build guide](local-build.en.md).

The cover builder reads one YAML mapping. The current reference configuration is [`config/example-cover.yml`](../config/example-cover.yml).

Copy that file when creating another cover. Keep the top-level sections and replace the image paths, output path, and composition values as needed. All image and output paths inside the YAML file are resolved relative to the repository root, not relative to the YAML file.

## Run with a configuration

From the repository root:

```bash
python scripts/build-cover.py
```

The command above uses `config/example-cover.yml`. To select another file:

```bash
python scripts/build-cover.py --config config/my-cover.yml
```

The path passed to `--config` is resolved from the current working directory.

## Configuration sections

### `output`

Controls the generated file.

| Key | Meaning |
| --- | --- |
| `path` | Destination path, relative to the repository root. |
| `format` | Image format passed to Pillow, for example `PNG`. |
| `optimize` | Enables the format's optimization option when saving. |

### `photo_processing`

A single switch for the built-in photo correction:

- `true` — apply the builder's fixed correction preset.
- `false` — keep the fitted source-photo colors without that correction.

If omitted, the value defaults to `true`. The individual correction filters are deliberately not exposed as YAML options.

### `modules`

The example YAML contains reserved declarations for optional modules:

```yaml
modules:
  satellite:
    enabled: false
  enhancement:
    enabled: false
```

These entries are declarative examples only. The current builder does not load or execute them, even if a value is changed to `true`. `satellite` remains an untouched photograph-specific legacy experiment. `enhancement` is a separate demonstration tool for post-processing an already generated cover, with its own `config/enhancement.yml`; it is not part of the main build pipeline. No module execution interface is currently planned.

### `canvas`

Defines output dimensions and the central photo band.

| Key | Meaning |
| --- | --- |
| `width`, `height` | Final image dimensions in pixels. |
| `reference_width`, `reference_height` | Coordinate system used by the layout. |
| `photo_band_height` | Height of the central photo band in reference-canvas units. |
| `divider.color` | RGB color of the diagonal separators. |
| `divider.width` | Separator width, scaled from the reference width. |

The builder scales horizontal and vertical geometry independently from the reference dimensions to the output dimensions.

### `layout`

Defines the slanted boundaries of the photo panels on the reference canvas.

- `top` contains the x-coordinates of panel boundaries along the top edge.
- `bottom` contains the corresponding x-coordinates along the bottom edge.

Both arrays must have the same number of entries. The number of photographs must be exactly one less than the number of boundary coordinates. For example, six boundary coordinates define five panels.

Change these coordinates only when changing the panel geometry. They are not pixel coordinates on the final output unless the reference and output canvas sizes are identical.

### `photos`

An ordered list of source photographs. Each entry contains:

| Key | Meaning |
| --- | --- |
| `path` | Source image path, relative to the repository root. |
| `centering` | Horizontal and vertical focal position used when fitting/cropping the image. |

Each source image is orientation-corrected and converted to RGB. It is fitted to the panel's 16:9 image area (1280×720 working format) before being placed in the composition. The list order determines the left-to-right panel order.

### `background`

Selects how the areas above and below the central photo band are filled.

#### `mode: image`

Uses one shared background image for both areas.

| Key | Meaning |
| --- | --- |
| `path` | Background image path, relative to the repository root. |
| `centering` | Focal position used when fitting the image to the output canvas. |
| `blur_radius` | Gaussian blur radius in output pixels. |
| `brightness` | Brightness multiplier; `1.0` leaves brightness unchanged. |
| `color` | Color/saturation multiplier; `1.0` leaves saturation unchanged. |
| `divider.color` | RGB color of the diagonal separators redrawn over the background. |
| `divider.width` | Width of those separators in output pixels. |

Only the upper and lower masked areas are replaced. The central photo band is preserved.

#### `mode: blurred_photo`

Uses a blurred extension of each corresponding project photograph instead of a shared background image.

| Key | Meaning |
| --- | --- |
| `blur_radius` | Blur radius in reference-canvas units; scaled to output height. |
| `brightness` | Brightness multiplier for the blurred extension. |

In this mode, the separators are drawn using `canvas.divider`. The `background.path`, `background.color`, and `background.divider` settings are not used.

If `background.mode` is omitted, the builder defaults to `blurred_photo`.

## Demonstration of additional color processing

The separate enhancement command uses `config/enhancement.yml`:

```bash
python scripts/enhance-cover.py
```

| Key | Meaning |
| --- | --- |
| `cover_config` | Path to the cover YAML whose canvas, layout, and shared background are reused. |
| `source` | Existing generated cover to process. |
| `output_dir` | Directory for generated variants and the comparison sheet. |
| `variants` | Non-empty list containing `shelf-vivid`, `shelf-vivid-plus`, or both. |

All paths in this file are relative to the repository root. The source cover must match the dimensions in the selected cover configuration, and that cover configuration must use `background.mode: image`. The enhancement command never writes over the source cover. It creates a PNG for each selected preset using the pattern `hackaday-cover-WIDTHxHEIGHT-enhancement-PRESET.png`, plus a JPEG comparison sheet named `hackaday-cover-WIDTHxHEIGHT-enhancement-comparison.jpg`.

The presets are fixed demonstrations of possible color treatments, not recommended defaults or a general-purpose color editor. The enhancement command is separate from the standard cover-building workflow and is not required for publication.

## Practical editing sequence

1. Copy `config/example-cover.yml` to a new YAML file.
2. Put the source photographs in `assets/source/` and, for `mode: image`, the background in `assets/background/`.
3. Update the paths in `photos` and `background.path`.
4. Adjust each photo's `centering` to choose the crop focus.
5. Keep `layout` unchanged for the established five-panel composition, or change both boundary arrays together when a different panel geometry is intended.
6. Set the output path and run the builder with `--config`.
7. Inspect the resulting image before replacing any published cover.
8. If an additional color treatment is useful, update `config/enhancement.yml` and run the separate enhancement command.

The repository's example configuration and its source images are intended as a working reference for the current five-panel composition. Check the rights to any photographs and background image before redistributing them or using them in another publication.
