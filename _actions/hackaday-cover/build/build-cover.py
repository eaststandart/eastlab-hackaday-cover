import argparse
from pathlib import Path

import yaml
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageOps, ImageStat


SCRIPT_ROOT = Path(__file__).resolve().parents[3]


def load_config(config_path):
    with config_path.open("r", encoding="utf-8") as file:
        config = yaml.safe_load(file)

    if not isinstance(config, dict):
        raise ValueError("Конфигурация должна быть YAML-объектом.")

    return config


def enhance_photo(image):
    """Мягкая коррекция шума, баланса белого, контраста и резкости."""
    softened = image.filter(ImageFilter.MedianFilter(size=3))
    image = Image.blend(image, softened, 0.12)

    means = ImageStat.Stat(image).mean
    target = sum(means) / 3
    gains = []
    for mean in means:
        gain = 1.0 if mean <= 0 else target / mean
        gain = max(0.97, min(1.03, 1.0 + (gain - 1.0) * 0.35))
        gains.append(gain)

    red, green, blue = image.split()
    red = red.point(lambda value: min(255, round(value * gains[0])))
    green = green.point(lambda value: min(255, round(value * gains[1])))
    blue = blue.point(lambda value: min(255, round(value * gains[2])))
    image = Image.merge("RGB", (red, green, blue))

    brightness = ImageStat.Stat(image.convert("L")).mean[0]
    exposure = 1.0 if brightness <= 1 else max(0.97, min(1.04, 128 / brightness))
    image = ImageEnhance.Brightness(image).enhance(exposure)
    image = ImageEnhance.Color(image).enhance(1.04)
    image = ImageEnhance.Contrast(image).enhance(1.06)
    image = image.filter(
        ImageFilter.UnsharpMask(radius=1.0, percent=55, threshold=3)
    )
    return image


def boundary_at(top_x, bottom_x, y, height):
    return top_x + (bottom_x - top_x) * y / height


def apply_image_background(
    canvas, background_config, root, size, photo_top, photo_bottom, top, bottom
):
    """Заменяет фоновые зоны общим изображением, не затрагивая фотополосу."""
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


def build_cover(config, root):
    output_config = config["output"]
    canvas_config = config["canvas"]
    background_config = config["background"]
    photos = config["photos"]

    background_mode = background_config.get("mode", "blurred_photo")
    if background_mode not in ("blurred_photo", "image"):
        raise ValueError(
            "background.mode должен быть blurred_photo или image."
        )

    size = (int(canvas_config["width"]), int(canvas_config["height"]))
    scale_x = size[0] / canvas_config["reference_width"]
    scale_y = size[1] / canvas_config["reference_height"]
    photo_height = round(canvas_config["photo_band_height"] * scale_y)
    photo_top = (size[1] - photo_height) // 2
    photo_bottom = photo_top + photo_height

    divider = canvas_config["divider"]
    divider_color = tuple(divider["color"])
    divider_width = round(divider["width"] * scale_x)
    background_blur = round(background_config.get("blur_radius", 26) * scale_y)
    background_brightness = background_config.get("brightness", 0.72)

    top = [round(x * scale_x) for x in config["layout"]["top"]]
    bottom = [round(x * scale_x) for x in config["layout"]["bottom"]]

    if len(photos) != len(top) - 1 or len(top) != len(bottom):
        raise ValueError(
            "Количество фотографий должно соответствовать числу панелей "
            "в layout.top и layout.bottom."
        )

    canvas = Image.new("RGB", size, (30, 34, 36))
    separators = []

    for index, photo_config in enumerate(photos):
        relative_path = photo_config["path"]
        centering = tuple(photo_config["centering"])
        source_path = root / relative_path
        if not source_path.is_file():
            raise FileNotFoundError(f"Не найден исходник: {relative_path}")

        with Image.open(source_path) as opened:
            source = ImageOps.exif_transpose(opened).convert("RGB")

        if source.size != (1280, 720):
            source = ImageOps.fit(
                source,
                (1280, 720),
                method=Image.Resampling.LANCZOS,
                centering=centering,
            )

        source = enhance_photo(source)

        left_top, right_top = top[index], top[index + 1]
        left_bottom, right_bottom = bottom[index], bottom[index + 1]
        x0 = min(left_top, left_bottom)
        x1 = max(right_top, right_bottom)
        panel_width = x1 - x0

        if background_mode == "blurred_photo":
            photo_background = ImageOps.fit(
                source,
                (panel_width, size[1]),
                method=Image.Resampling.LANCZOS,
                centering=centering,
            ).filter(ImageFilter.GaussianBlur(background_blur))
            photo_background = ImageEnhance.Brightness(
                photo_background
            ).enhance(background_brightness)

            full_mask = Image.new("L", (panel_width, size[1]), 0)
            full_draw = ImageDraw.Draw(full_mask)
            full_draw.polygon(
                [
                    (left_top - x0, 0),
                    (right_top - x0, 0),
                    (right_bottom - x0, size[1] - 1),
                    (left_bottom - x0, size[1] - 1),
                ],
                fill=255,
            )
            canvas.paste(photo_background, (x0, 0), full_mask)

        photo = ImageOps.fit(
            source,
            (panel_width, photo_height),
            method=Image.Resampling.LANCZOS,
            centering=centering,
        )
        band_mask = Image.new("L", (panel_width, photo_height), 0)
        band_draw = ImageDraw.Draw(band_mask)
        band_draw.polygon(
            [
                (boundary_at(left_top, left_bottom, photo_top, size[1]) - x0, 0),
                (boundary_at(right_top, right_bottom, photo_top, size[1]) - x0, 0),
                (
                    boundary_at(right_top, right_bottom, photo_bottom, size[1]) - x0,
                    photo_height - 1,
                ),
                (
                    boundary_at(left_top, left_bottom, photo_bottom, size[1]) - x0,
                    photo_height - 1,
                ),
            ],
            fill=255,
        )
        canvas.paste(photo, (x0, photo_top), band_mask)

        if index < len(photos) - 1:
            separators.append(((right_top, 0), (right_bottom, size[1] - 1)))

    draw = ImageDraw.Draw(canvas)
    for start, finish in separators:
        draw.line((start, finish), fill=divider_color, width=divider_width)

    if background_mode == "image":
        apply_image_background(
            canvas,
            background_config,
            root,
            size,
            photo_top,
            photo_bottom,
            top,
            bottom,
        )

    output_path = root / output_config["path"]
    output_path.parent.mkdir(parents=True, exist_ok=True)
    image_format = output_config.get("format", "PNG")
    canvas.save(
        output_path,
        image_format,
        optimize=bool(output_config.get("optimize", True)),
    )

    with Image.open(output_path) as result:
        if result.size != size:
            raise RuntimeError(f"Неверный размер: {result.size}")

    print(
        f"[hackaday-cover] Готово: {output_path} ({size[0]}x{size[1]}), "
        f"полоса фото {photo_height}px, фон: {background_mode}"
    )


def main():
    parser = argparse.ArgumentParser(
        description="Сборка обложки Hackaday по YAML-конфигурации."
    )
    parser.add_argument(
        "--config",
        type=Path,
        default=SCRIPT_ROOT / "config/example-cover.yml",
        help="Путь к YAML-конфигурации.",
    )
    args = parser.parse_args()

    config_path = args.config
    if not config_path.is_absolute():
        config_path = Path.cwd() / config_path

    config = load_config(config_path)
    build_cover(config, SCRIPT_ROOT)


if __name__ == "__main__":
    main()
