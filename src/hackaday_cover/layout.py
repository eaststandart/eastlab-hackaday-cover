#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
@module  layout.py
@about   Модуль геометрии диагональных компоновок обложки.
@purpose Расчёт координат границ диагональных фотопанелей.
@author  EastLab
@version 1.0.0
"""

def boundary_at(top_x, bottom_x, y, height):
    """Return the horizontal coordinate of a slanted panel edge at y."""
    return top_x + (bottom_x - top_x) * y / height
