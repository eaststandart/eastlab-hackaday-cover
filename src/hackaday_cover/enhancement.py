#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
@module  enhancement.py
@about   Модуль дополнительной обработки обложки Hackaday.
@purpose Применение настраиваемых вариантов цветовой и тональной обработки готовой обложки.
@author  EastLab
@version 1.0.0
"""

import argparse
from pathlib import Path

import yaml
from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter, ImageOps

from .builder import PROJECT_ROOT, load_config


VARIANTS = {
    "shelf-vivid": {
        "background_brightness": 1.10,
        "background_color": 1.28,
        "background_contrast": 1.10,
        "photo_color": 1.08,
        "photo_contrast": 1.04,
        "photo_brightness": 1.015,
        "photo_sharpness": 1.08,
        "shelf_brightness": 1.12,
        "shelf_color": 1.32,
        "shelf_contrast": 1.10,
    },
    "shelf-vivid-plus": {
        "background_brightness": 1.14,
        "background_color": 1.38,
        "background_contrast": 1.13,
        "photo_color": 1.10,
        "photo_contrast": 1.05,
        "photo_brightness": 1.02,
        "photo_sharpness": 1.10,
        "shelf_brightness": 1.18,
        "shelf_color": 1.45,
        "shelf_contrast": 1.14,
    },
}


def make_masks(size, photo_top, photo_bottom, top_x, bottom_x):
    width, height = size
    if len(top_x) != len(bottom_x) or len(top_x) < 2:
        raise ValueError("Массивы layout.top и layout.bottom должны иметь одинаковую длину.")

    top_mask = Image.new("L", size, 0)
    bottom_mask = Image.new("L", size, 0)
    photo_mask = Image.new("L", size, 0)
    top_draw = ImageDraw.Draw(top_mask)
    bottom_draw = ImageDraw.Draw(bottom_mask)
    photo_draw = ImageDraw.Draw(photo_mask)

    for index in range(len(top_x) - 1):
        left_top, right_top = top_x[index:index + 2]
        left_bottom, right_bottom = bottom_x[index:index + 2]
        top_left = left_top + (left_bottom - left_top) * photo_top / height
        top_right = right_top + (right_bottom - right_top) * photo_top / height
        bottom_left = left_top + (left_bottom - left_top) * photo_bottom / height
        bottom_right = right_top + (right_bottom - right_top) * photo_bottom / height

        top_draw.polygon(
            [(left_top, 0), (right_top, 0), (top_right, photo_top), (top_left, photo_top)],
            fill=255,
        )
        bottom_draw.polygon(
            [
                (bottom_left, photo_bottom),
                (bottom_right, photo_bottom),
                (right_bottom, height - 1),
                (left_bottom, height - 1),
            ],
            fill=255,
        )
        photo_draw.polygon(
            [
                (top_left, photo_top),
                (top_right, photo_top),
                (bottom_right, photo_bottom),
                (bottom_left, photo_bottom),
            ],
            fill=255,
        )

    return top_mask, bottom_mask, photo_mask


def make_background_mask(image):
    edges = image.convert("L").filter(ImageFilter.FIND_EDGES)
    edges = edges.filter(ImageFilter.GaussianBlur(2.2))
    protect = edges.point(
        lambda value: 0 if value <= 10 else
        255 if value >= 42 else int((value - 10) * 255 / 32)
    )
    return ImageOps.invert(protect).filter(ImageFilter.GaussianBlur(1.4))


def grade_photos(image, settings):
    layer = ImageEnhance.Brightness(image).enhance(settings["photo_brightness"])
    layer = ImageEnhance.Color(layer).enhance(settings["photo_color"])
    layer = ImageEnhance.Contrast(layer).enhance(settings["photo_contrast"])
    layer = ImageEnhance.Sharpness(layer).enhance(settings["photo_sharpness"])
    detail = layer.filter(ImageFilter.UnsharpMask(radius=1.5, percent=28, threshold=4))
    return Image.blend(layer, detail, 0.18)


def grade_shelves(image, settings):
    layer = ImageEnhance.Brightness(image).enhance(settings["shelf_brightness"])
    layer = ImageEnhance.Color(layer).enhance(settings["shelf_color"])
    return ImageEnhance.Contrast(layer).enhance(settings["shelf_contrast"])


def build_variant(original, workshop, geometry, settings):
    width, height = original.size
    photo_top = geometry["photo_top"]
    photo_bottom = geometry["photo_bottom"]
    top_x = geometry["top"]
    bottom_x = geometry["bottom"]
    background_blur = geometry["background_blur"]
    background_centering = geometry["background_centering"]
    top_mask, bottom_mask, photo_mask = make_masks(
        original.size, photo_top, photo_bottom, top_x, bottom_x
    )
    result = original.copy()

    fill = ImageOps.fit(
        workshop,
        original.size,
        method=Image.Resampling.LANCZOS,
        centering=background_centering,
    ).filter(ImageFilter.GaussianBlur(background_blur))
    fill = ImageEnhance.Brightness(fill).enhance(settings["background_brightness"])
    fill = ImageEnhance.Color(fill).enhance(settings["background_color"])
    fill = ImageEnhance.Contrast(fill).enhance(settings["background_contrast"])

    top_layer = Image.new("RGB", original.size, (0, 0, 0))
    top_layer.paste(fill.crop((0, 0, width, photo_top)), (0, 0))
    result.paste(top_layer, (0, 0), top_mask)

    bottom_layer = Image.new("RGB", original.size, (0, 0, 0))
    bottom_layer.paste(
        fill.crop((0, photo_bottom, width, height)), (0, photo_bottom)
    )
    result.paste(bottom_layer, (0, 0), bottom_mask)

    photo_layer = grade_photos(result, settings)
    result.paste(photo_layer, (0, 0), photo_mask)

    shelf_layer = grade_shelves(result, settings)
    for index in range(len(top_x) - 1):
        panel = Image.new("L", original.size, 0)
        draw = ImageDraw.Draw(panel)
        left_top, right_top = top_x[index:index + 2]
        left_bottom, right_bottom = bottom_x[index:index + 2]
        panel_top_left = left_top + (left_bottom - left_top) * photo_top / height
        panel_top_right = right_top + (right_bottom - right_top) * photo_top / height
        panel_bottom_left = left_top + (left_bottom - left_top) * photo_bottom / height
        panel_bottom_right = right_top + (right_bottom - right_top) * photo_bottom / height
        draw.polygon(
            [
                (panel_top_left, photo_top),
                (panel_top_right, photo_top),
                (panel_bottom_right, photo_bottom),
                (panel_bottom_left, photo_bottom),
            ],
            fill=255,
        )
        local_mask = ImageChops.multiply(make_background_mask(result), panel)
        result.paste(shelf_layer, (0, 0), local_mask)

    draw = ImageDraw.Draw(result)
    divider = geometry["divider"]
    for index in range(1, len(top_x) - 1):
        draw.line(
            (top_x[index], 0, bottom_x[index], height - 1),
            fill=divider["color"],
            width=divider["width"],
        )
    return result


def build_enhancements(config, cover_config, root=PROJECT_ROOT):
    source_path = root / config["source"]
    output_dir = root / config["output_dir"]
    background_config = cover_config["background"]
    if background_config.get("mode") != "image" or not background_config.get("path"):
        raise ValueError("Для enhancement требуется background.mode: image с указанным path.")

    background_path = root / background_config["path"]
    for path in (source_path, background_path):
        if not path.is_file():
            raise FileNotFoundError(f"Не найден обязательный файл: {path}")

    canvas = cover_config["canvas"]
    width, height = int(canvas["width"]), int(canvas["height"])
    if width <= 0 or height <= 0:
        raise ValueError("Размеры canvas должны быть положительными.")

    with Image.open(source_path) as opened:
        original = ImageOps.exif_transpose(opened).convert("RGB")
    if original.size != (width, height):
        raise ValueError(
            f"Размер исходной обложки {original.size} не совпадает с canvas {(width, height)}."
        )
    with Image.open(background_path) as opened:
        workshop = ImageOps.exif_transpose(opened).convert("RGB")

    reference_width = float(canvas["reference_width"])
    reference_height = float(canvas["reference_height"])
    photo_height = round(canvas["photo_band_height"] * height / reference_height)
    photo_top = (height - photo_height) // 2
    photo_bottom = photo_top + photo_height
    top_x = [round(value * width / reference_width) for value in cover_config["layout"]["top"]]
    bottom_x = [round(value * width / reference_width) for value in cover_config["layout"]["bottom"]]
    if len(top_x) != len(bottom_x) or len(top_x) < 2:
        raise ValueError("Массивы layout.top и layout.bottom должны иметь одинаковую длину.")
    if len(top_x) != len(cover_config["photos"]) + 1:
        raise ValueError("Геометрия layout не соответствует количеству фотографий.")

    divider_config = background_config.get("divider", canvas.get("divider", {}))
    divider_color = tuple(divider_config.get("color", canvas["divider"]["color"]))
    divider_width = int(divider_config.get("width", canvas["divider"]["width"]))
    variants = config.get("variants", list(VARIANTS))
    if not isinstance(variants, list) or not variants:
        raise ValueError("variants должен быть непустым списком.")
    if len(set(variants)) != len(variants):
        raise ValueError("В variants не должно быть повторяющихся имён.")
    unknown = [name for name in variants if name not in VARIANTS]
    if unknown:
        raise ValueError(f"Неизвестные варианты enhancement: {', '.join(unknown)}")

    geometry = {
        "photo_top": photo_top,
        "photo_bottom": photo_bottom,
        "top": top_x,
        "bottom": bottom_x,
        "background_blur": float(background_config.get("blur_radius", 3)),
        "background_centering": tuple(background_config.get("centering", [0.5, 0.5])),
        "divider": {"color": divider_color, "width": divider_width},
    }

    output_dir.mkdir(parents=True, exist_ok=True)
    results = []
    for name in variants:
        result = build_variant(original, workshop, geometry, VARIANTS[name])
        target = output_dir / f"hackaday-cover-{width}x{height}-enhancement-{name}.png"
        if target.resolve() == source_path.resolve():
            raise ValueError("Выходной файл не должен совпадать с исходной обложкой.")
        result.save(target, "PNG", optimize=True)
        results.append((name, result))
        print(f"[hackaday-cover-enhancement] variant={name} saved={target}")

    thumb_width = min(975, width)
    thumb_height = round(height * thumb_width / width)
    header = 36
    columns = 2
    rows = (len(results) + columns) // columns
    sheet = Image.new(
        "RGB",
        (thumb_width * columns, (thumb_height + header) * rows),
        "white",
    )
    draw = ImageDraw.Draw(sheet)
    comparison_items = [("original", original)] + results
    for index, (name, image) in enumerate(comparison_items):
        x = (index % columns) * thumb_width
        y = (index // columns) * (thumb_height + header)
        draw.text((x + 12, y + 10), name.upper(), fill=(20, 20, 20))
        sheet.paste(
            image.resize((thumb_width, thumb_height), Image.Resampling.LANCZOS),
            (x, y + header),
        )
    comparison = output_dir / f"hackaday-cover-{width}x{height}-enhancement-comparison.jpg"
    sheet.save(comparison, "JPEG", quality=96, optimize=True)
    print(f"[hackaday-cover-enhancement] comparison={comparison}")
    return [output_dir / f"hackaday-cover-{width}x{height}-enhancement-{name}.png" for name in variants], comparison


def main():
    parser = argparse.ArgumentParser(
        description="Дополнительная цветовая обработка готовой обложки Hackaday."
    )
    parser.add_argument(
        "--config",
        type=Path,
        default=PROJECT_ROOT / "config" / "enhancement.yml",
        help="Путь к YAML-конфигурации.",
    )
    args = parser.parse_args()
    config_path = args.config
    if not config_path.is_absolute():
        config_path = Path.cwd() / config_path
    config = load_config(config_path)
    cover_config_path = PROJECT_ROOT / config["cover_config"]
    cover_config = load_config(cover_config_path)
    build_enhancements(config, cover_config, PROJECT_ROOT)


if __name__ == "__main__":
    main()
