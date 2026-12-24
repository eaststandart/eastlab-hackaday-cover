#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
@module  build-cover.py
@about   Командный интерфейс сборки обложки Hackaday.
@purpose Запуск сборщика обложки из конфигурационного файла.
@author  EastLab
@version 1.0.0
"""

import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from hackaday_cover.builder import main


if __name__ == "__main__":
    main()
