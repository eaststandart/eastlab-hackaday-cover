#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
@module  test_layout.py
@about   Тесты геометрии компоновки обложки.
@purpose Проверка расчёта координат границ диагональных фотопанелей.
@author  EastLab
@version 1.0.0
"""

import unittest

from hackaday_cover.layout import boundary_at


class BoundaryAtTests(unittest.TestCase):
    def test_top_and_bottom_endpoints(self):
        self.assertEqual(boundary_at(10, 30, 0, 100), 10)
        self.assertEqual(boundary_at(10, 30, 100, 100), 30)

    def test_midpoint(self):
        self.assertEqual(boundary_at(10, 30, 50, 100), 20)


if __name__ == "__main__":
    unittest.main()
