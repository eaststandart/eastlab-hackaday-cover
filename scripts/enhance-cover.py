#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
@module  enhance-cover.py
@about   Командный интерфейс дополнительной обработки обложки Hackaday.
@purpose Запуск необязательного этапа усиления цветопередачи готовой обложки.
@author  EastLab
@version 1.0.0
"""

import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from hackaday_cover.enhancement import main


if __name__ == "__main__":
    main()
