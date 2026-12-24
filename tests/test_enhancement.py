#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
@module  test_enhancement.py
@about   Тесты дополнительной обработки обложки.
@purpose Проверка вариантов цветовой обработки и формирования масок.
@author  EastLab
@version 1.0.0
"""

import tempfile
import unittest
from pathlib import Path

from PIL import Image

from hackaday_cover.enhancement import (
    VARIANTS,
    build_enhancements,
    make_masks,
)


class EnhancementMaskTests(unittest.TestCase):
    def test_masks_cover_their_respective_regions(self):
        top, bottom, photo = make_masks(
            (200, 100), 20, 80, [0, 100, 200], [0, 80, 200]
        )
        self.assertEqual(top.getpixel((40, 5)), 255)
        self.assertEqual(bottom.getpixel((40, 95)), 255)
        self.assertEqual(photo.getpixel((50, 50)), 255)
        self.assertEqual(top.getpixel((50, 50)), 0)
        self.assertEqual(bottom.getpixel((50, 50)), 0)

    def test_invalid_layout_arrays_are_rejected(self):
        with self.assertRaisesRegex(ValueError, "одинаковую длину"):
            make_masks((100, 50), 10, 40, [0, 50, 100], [0, 100])


class EnhancementIntegrationTests(unittest.TestCase):
    def _fixture(self, root):
        source = root / "cover.png"
        background = root / "background.jpg"
        Image.new("RGB", (200, 100), (90, 110, 130)).save(source)
        Image.new("RGB", (100, 100), (140, 80, 50)).save(background)
        cover_config = {
            "canvas": {
                "width": 200,
                "height": 100,
                "reference_width": 200,
                "reference_height": 100,
                "photo_band_height": 40,
                "divider": {"color": [247, 247, 244], "width": 2},
            },
            "layout": {
                "top": [0, 40, 80, 120, 160, 200],
                "bottom": [0, 30, 70, 110, 150, 200],
            },
            "photos": [{} for _ in range(5)],
            "background": {
                "mode": "image",
                "path": "background.jpg",
                "centering": [0.5, 0.5],
                "blur_radius": 1,
                "divider": {"color": [247, 247, 244], "width": 2},
            },
        }
        config = {
            "source": "cover.png",
            "output_dir": "output/enhancement",
            "variants": ["shelf-vivid"],
        }
        return source, config, cover_config

    def test_creates_variant_and_comparison_without_changing_source(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source, config, cover_config = self._fixture(root)
            before = source.read_bytes()
            outputs, comparison = build_enhancements(config, cover_config, root)
            self.assertEqual(source.read_bytes(), before)
            self.assertEqual(len(outputs), 1)
            self.assertTrue(outputs[0].is_file())
            self.assertEqual(
                outputs[0].name,
                "hackaday-cover-200x100-enhancement-shelf-vivid.png",
            )
            self.assertEqual(
                comparison.name,
                "hackaday-cover-200x100-enhancement-comparison.jpg",
            )
            self.assertTrue(comparison.is_file())
            with Image.open(outputs[0]) as result:
                self.assertEqual(result.size, (200, 100))

    def test_source_dimensions_must_match_cover_config(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source, config, cover_config = self._fixture(root)
            cover_config["canvas"]["width"] = 201
            with self.assertRaisesRegex(ValueError, "не совпадает с canvas"):
                build_enhancements(config, cover_config, root)

    def test_unknown_variant_is_rejected(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source, config, cover_config = self._fixture(root)
            config["variants"] = ["unknown"]
            with self.assertRaisesRegex(ValueError, "Неизвестные варианты"):
                build_enhancements(config, cover_config, root)

    def test_missing_source_is_reported(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source, config, cover_config = self._fixture(root)
            source.unlink()
            with self.assertRaises(FileNotFoundError):
                build_enhancements(config, cover_config, root)


if __name__ == "__main__":
    unittest.main()
