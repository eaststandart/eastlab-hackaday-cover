# Architecture

The project separates reusable cover generation from project-specific image
experiments.

- `src/hackaday_cover/` contains the reusable Python package.
- `scripts/` contains command-line entry points.
- `config/` contains user-editable YAML recipes.
- `assets/` is the local input area for photographs and backgrounds.
- `output/` contains generated images and is excluded from Git.
- `experiments/legacy/` preserves earlier standalone experiments. These
  scripts are retained as references and are not part of the supported CLI.
- `tests/` contains automated checks for reusable logic.

The first package extraction preserves the existing cover-building operations.
The image-processing algorithms should be changed only in separate, reviewable
steps with image comparisons against known reference outputs.
