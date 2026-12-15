# Reusable YAML examples

This directory contains generic configuration examples for a five-photo cover. They use placeholder image paths and do not include photographs or backgrounds from TechLab.

## Available configurations

- [Shared image background](configs/five-photo-image-background.yml) — uses one background image for the upper and lower areas.
- [Blurred photo background](configs/five-photo-blurred-photo-background.yml) — creates the upper and lower background areas from blurred extensions of the corresponding panel photographs.

## How to use

1. Copy the required YAML file and rename it for your project.
2. Place your own five photographs and, for the shared-image mode, your own background image in the repository.
3. Replace every placeholder path under `assets/my-cover/` with the actual path to your files.
4. Adjust the photo centering values if needed.
5. Run the builder from the repository root. For example:

```bash
python scripts/build-cover.py --config examples/configs/five-photo-image-background.yml
```

The example files preserve the established five-panel geometry. They are starting points, not ready-to-run configurations: the placeholder images must be supplied by the user.

See the [YAML configuration reference](../docs/configuration.md) for all settings and supported background modes. For local dependency installation and build instructions, see the [local build guide](../docs/local-build.md). The project-specific working example remains in [config/example-cover.yml](../config/example-cover.yml). Its photographs and background are included to demonstrate the current TechLab composition; check image rights before redistributing or reusing them.
