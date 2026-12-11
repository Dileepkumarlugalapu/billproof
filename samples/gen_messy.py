"""Generate 'messy photo' variants of the sample invoices.

Conditions: rotate8, perspective, lowlight, glare, blur_noise, jpeg45.
Deterministic (fixed seed). Output: samples/messy/<sample>__<condition>.png

These are LAB SIMULATIONS of photo degradation, not real phone photos.
Real-capture measurement still requires photographing printed sheets
(see docs/PHASE2_WORKSHEET.md).
"""
from __future__ import annotations

import io
import random
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

HERE = Path(__file__).parent
OUT = HERE / "messy"
SAMPLES = ["clean-1", "clean-2", "tampered-total", "bad-gstin", "inflated-line", "consistent-tamper"]


def rotate8(img: Image.Image) -> Image.Image:
    return img.rotate(8, resample=Image.BICUBIC, expand=True, fillcolor="white")


def perspective(img: Image.Image) -> Image.Image:
    # QUAD order: upper-left, lower-left, lower-right, upper-right (source points
    # mapped onto the full output rectangle) — a trapezoid like a skewed photo.
    w, h = img.size
    quad = (70, 25, 10, h - 80, w - 60, h - 15, w - 110, 70)
    return img.transform((w, h), Image.QUAD, quad, resample=Image.BICUBIC, fillcolor="white")


def lowlight(img: Image.Image) -> Image.Image:
    img = ImageEnhance.Brightness(img).enhance(0.55)
    return ImageEnhance.Contrast(img).enhance(0.85)


def glare(img: Image.Image) -> Image.Image:
    overlay = Image.new("L", img.size, 0)
    d = ImageDraw.Draw(overlay)
    w, h = img.size
    d.ellipse([w * 0.35, h * 0.15, w * 0.85, h * 0.55], fill=110)
    overlay = overlay.filter(ImageFilter.GaussianBlur(60))
    white = Image.new("RGB", img.size, "white")
    return Image.composite(white, img.convert("RGB"), overlay)


def blur_noise(img: Image.Image, rng: random.Random) -> Image.Image:
    img = img.filter(ImageFilter.GaussianBlur(1.4))
    px = img.load()
    w, h = img.size
    for _ in range(1200):
        x, y = rng.randrange(w), rng.randrange(h)
        v = rng.randrange(90, 170)
        px[x, y] = (v, v, v)
    return img


def jpeg45(img: Image.Image) -> Image.Image:
    buf = io.BytesIO()
    img.convert("RGB").save(buf, format="JPEG", quality=45)
    buf.seek(0)
    return Image.open(buf).copy()


def main() -> None:
    OUT.mkdir(exist_ok=True)
    rng = random.Random(11)
    for name in SAMPLES:
        src = Image.open(HERE / f"{name}.png").convert("RGB")
        variants = {
            "rotate8": rotate8(src),
            "perspective": perspective(src),
            "lowlight": lowlight(src),
            "glare": glare(src),
            "blur_noise": blur_noise(src, rng),
            "jpeg45": jpeg45(src),
        }
        for cond, im in variants.items():
            im.save(OUT / f"{name}__{cond}.png")
    print(f"wrote {len(SAMPLES) * 6} messy variants to {OUT}")


if __name__ == "__main__":
    main()
