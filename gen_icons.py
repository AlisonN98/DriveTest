# Gera icon-192.png, icon-512.png, apple-touch-icon.png (180x180)
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

GREEN = (0, 112, 60)


def make_size(size, path: Path):
    img = Image.new("RGB", (size, size), GREEN)
    draw = ImageDraw.Draw(img)
    try:
        font = ImageFont.truetype("segoeuib.ttf", int(size * 0.45))
    except OSError:
        try:
            font = ImageFont.truetype("arial.ttf", int(size * 0.45))
        except OSError:
            font = ImageFont.load_default()
    ch = "T"
    bbox = draw.textbbox((0, 0), ch, font=font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    x, y = (size - tw) // 2, (size - th) // 2 - int(size * 0.05)
    draw.text((x, y), ch, fill=(255, 255, 255), font=font)
    img.save(path, "PNG")


if __name__ == "__main__":
    base = Path(__file__).resolve().parent
    make_size(192, base / "icon-192.png")
    make_size(512, base / "icon-512.png")
    make_size(180, base / "apple-touch-icon.png")
    print("OK: icon-192.png, icon-512.png, apple-touch-icon.png")
