#!/usr/bin/env python3
"""Command-line entry point for optional Hackaday cover enhancement."""

import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from hackaday_cover.enhancement import main


if __name__ == "__main__":
    main()
