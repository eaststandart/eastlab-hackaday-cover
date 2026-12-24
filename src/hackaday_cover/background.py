#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
@module  background.py
@about   Модуль обработки фоновых областей обложки.
@purpose Формирование фоновых областей обложки с использованием подготовленного изображения.
@author  EastLab
@version 1.0.0
"""

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageOps

from .layout import boundary_at


def apply_image_background(
    canvas, background_config, root, size, photo_top, photo_bottom, top, bottom
):
    """Replace only the upper and lower areas with one shared background image."""
    image_path = root / background_config["path"]
    if not image_path.is_file():
        raise FileNotFoundError(f"Не найден файл фонового изображения: {image_path}")

    with Image.open(image_path) as opened:
        background = ImageOps.exif_transpose(opened).convert("RGB")

    background = ImageOps.fit(
        background,
        size,
        method=Image.Resampling.LANCZOS,
        centering=tuple(background_config.get("centering", [0.5, 0.5])),
    )
    blur_radius = background_config.get("blur_radius", 3)
    if blur_radius:
        background = background.filter(ImageFilter.GaussianBlur(blur_radius))
    background = ImageEnhance.Brightness(background).enhance(
        background_config.get("brightness", 0.72)
    )
    background = ImageEnhance.Color(background).enhance(
        background_config.get("color", 0.82)
    )

    width, height = size
    top_mask = Image.new("L", size, 0)
    bottom_mask = Image.new("L", size, 0)
    top_draw = ImageDraw.Draw(top_mask)
    bottom_draw = ImageDraw.Draw(bottom_mask)

    for index in range(len(top) - 1):
        lt, rt = top[index], top[index + 1]
        lb, rb = bottom[index], bottom[index + 1]

        top_left = boundary_at(lt, lb, photo_top, height)
        top_right = boundary_at(rt, rb, photo_top, height)
        top_draw.polygon(
            [(lt, 0), (rt, 0), (top_right, photo_top), (top_left, photo_top)],
            fill=255,
        )

        bottom_left = boundary_at(lt, lb, photo_bottom, height)
        bottom_right = boundary_at(rt, rb, photo_bottom, height)
        bottom_draw.polygon(
            [
                (bottom_left, photo_bottom),
                (bottom_right, photo_bottom),
                (rb, height - 1),
                (lb, height - 1),
            ],
            fill=255,
        )

    canvas.paste(background, (0, 0), top_mask)
    canvas.paste(background, (0, 0), bottom_mask)

    divider = background_config.get("divider", {})
    divider_color = tuple(divider.get("color", [247, 247, 244]))
    divider_width = int(divider.get("width", 8))
    draw = ImageDraw.Draw(canvas)
    for index in range(1, len(top) - 1):
        draw.line(
            (top[index], 0, bottom[index], height - 1),
            fill=divider_color,
            width=divider_width,
        )
