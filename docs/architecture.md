# Architecture

The project separates reusable cover generation from optional post-processing and
project-specific experiments.

- `src/hackaday_cover/builder.py` contains the main YAML-driven cover builder.
- `src/hackaday_cover/enhancement.py` contains optional post-processing for an
  already generated cover. It is not called by the main builder.
- `scripts/` contains command-line entry points for the separate tools.
- `config/` contains user-editable YAML recipes.
- `assets/` is the local input area for photographs and backgrounds.
- `output/` contains generated images and is excluded from Git.
- `experiments/legacy/` preserves earlier standalone experiments. The legacy
  enhancement script is retained as a reference; `satellite.py` remains a
  photograph-specific experiment and is not part of the supported CLI.
- `tests/` contains automated checks for reusable logic and tool behavior.

The enhancement tool derives its panel geometry and background path from the
selected cover configuration. It remains a separate post-processing command and
does not alter the main builder's output.

The `modules` section in the example YAML is currently declarative only. Both
`satellite` and `enhancement` are set to `enabled: false`; the builder does not
load these entries or execute modules from them. This records a possible future
extension point without changing the current processing pipeline. The legacy
`satellite.py` file is intentionally left untouched.

Image-processing algorithms should be changed only in separate, reviewable steps
with image comparisons against known reference outputs.
