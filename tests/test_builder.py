#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
@module  test_builder.py
@about   Тесты сборщика обложки Hackaday.
@purpose Проверка сборки обложки, загрузки конфигурации и формирования фоновых масок.
@author  EastLab
@version 1.0.0
"""

import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import yaml
from PIL import Image

from hackaday_cover.background import apply_image_background
from hackaday_cover.builder import build_cover, load_config


class BackgroundMaskTests(unittest.TestCase):
    def test_image_background_changes_only_outer_areas_and_restores_divider(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            background_path = root / "background.png"
            Image.new("RGB", (100, 80), (255, 0, 0)).save(background_path)
            canvas = Image.new("RGB", (100, 80), (0, 0, 255))

            apply_image_background(
                canvas,
                {
                    "path": "background.png",
                    "blur_radius": 0,
                    "brightness": 1.0,
                    "color": 1.0,
                    "divider": {"color": [255, 255, 255], "width": 3},
                },
                root,
                (100, 80),
                20,
                60,
                [0, 50, 100],
                [0, 50, 100],
            )

            self.assertEqual(canvas.getpixel((20, 5)), (255, 0, 0))
            self.assertEqual(canvas.getpixel((20, 75)), (255, 0, 0))
            self.assertEqual(canvas.getpixel((20, 40)), (0, 0, 255))
            self.assertEqual(canvas.getpixel((50, 5)), (255, 255, 255))

    def test_missing_background_raises_file_not_found(self):
        with tempfile.TemporaryDirectory() as temporary:
            with self.assertRaises(FileNotFoundError):
                apply_image_background(
                    Image.new("RGB", (20, 20)),
                    {"path": "missing.png"},
                    Path(temporary),
                    (20, 20),
                    5,
                    15,
                    [0, 10, 20],
                    [0, 10, 20],
                )


class ConfigLoadingTests(unittest.TestCase):
    def test_non_mapping_yaml_is_rejected(self):
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / "config.yml"
            path.write_text("- item\n- item\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "YAML-объектом"):
                load_config(path)

    def test_malformed_yaml_propagates_parser_error(self):
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / "config.yml"
            path.write_text("canvas: [1, 2\n", encoding="utf-8")
            with self.assertRaises(yaml.YAMLError):
                load_config(path)

    def test_missing_config_file_raises_file_not_found(self):
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / "missing.yml"
            with self.assertRaises(FileNotFoundError):
                load_config(path)


class BuildCoverTests(unittest.TestCase):
    def _make_config(self, root):
        colors = [
            (220, 20, 20),
            (20, 180, 20),
            (20, 20, 220),
            (220, 180, 20),
            (180, 20, 180),
        ]
        photos = []
        for index, color in enumerate(colors):
            relative_path = f"photo-{index}.png"
            Image.new("RGB", (1280, 720), color).save(root / relative_path)
            photos.append({"path": relative_path, "centering": [0.5, 0.5]})

        return {
            "output": {"path": "output/cover.png", "format": "PNG"},
            "canvas": {
                "width": 1000,
                "height": 400,
                "reference_width": 1000,
                "reference_height": 400,
                "photo_band_height": 200,
                "divider": {"color": [255, 255, 255], "width": 2},
            },
            "layout": {
                "top": [0, 200, 400, 600, 800, 1000],
                "bottom": [0, 100, 300, 500, 700, 1000],
            },
            "background": {
                "mode": "blurred_photo",
                "blur_radius": 1,
                "brightness": 0.5,
            },
            "photos": photos,
        }, colors

    def test_build_creates_expected_size_and_five_panel_band(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            config, colors = self._make_config(root)

            with patch("hackaday_cover.builder.enhance_photo", side_effect=lambda image: image):
                output_path = build_cover(config, root)

            self.assertTrue(output_path.is_file())
            with Image.open(output_path) as result:
                self.assertEqual(result.size, (1000, 400))
                self.assertEqual(result.format, "PNG")
                sample_x = [75, 250, 450, 650, 875]
                for x, expected_color in zip(sample_x, colors):
                    with self.subTest(panel_x=x):
                        self.assertEqual(result.convert("RGB").getpixel((x, 200)), expected_color)

    def test_photo_processing_can_be_disabled(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            config, colors = self._make_config(root)
            config["photo_processing"] = False

            with patch(
                "hackaday_cover.builder.enhance_photo",
                side_effect=AssertionError("Photo correction should be skipped"),
            ):
                output_path = build_cover(config, root)

            with Image.open(output_path) as result:
                for x, expected_color in zip([75, 250, 450, 650, 875], colors):
                    with self.subTest(panel_x=x):
                        self.assertEqual(
                            result.convert("RGB").getpixel((x, 200)),
                            expected_color,
                        )

    def test_photo_processing_must_be_boolean(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            config, _ = self._make_config(root)
            config["photo_processing"] = "off"

            with self.assertRaisesRegex(ValueError, "photo_processing"):
                build_cover(config, root)

    def test_missing_photo_path_is_reported(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            config, _ = self._make_config(root)
            config["photos"][0]["path"] = "missing-photo.png"

            with self.assertRaisesRegex(FileNotFoundError, "missing-photo.png"):
                build_cover(config, root)


if __name__ == "__main__":
    unittest.main()
