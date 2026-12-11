"""Generate printable sample GST invoices (PNG) for OCR testing.

Requires Pillow: pip install pillow
Run: python3 samples/gen_samples.py
Outputs samples/clean-1.png, clean-2.png, tampered-total.png,
bad-gstin.png, inflated-line.png, consistent-tamper.png
"""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).parent
W, H = 1400, 920


def font(size: int):
    for path in (
        "/System/Library/Fonts/Supplemental/Arial.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ):
        try:
            return ImageFont.truetype(path, size)
        except OSError:
            continue
    return ImageFont.load_default()


def render(name: str, *, gstin: str, inv_no: str, lines: list[tuple[str, int]],
           taxable: int, tax: int, total: int) -> None:
    img = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(img)
    f_title, f_body, f_small = font(44), font(32), font(26)
    y = 50
    d.text((60, y), "TAX INVOICE", fill="black", font=f_title); y += 80
    d.text((60, y), f"Supplier GSTIN: {gstin}", fill="black", font=f_body); y += 55
    d.text((60, y), f"Invoice No: {inv_no}", fill="black", font=f_body); y += 80
    for desc, amt in lines:
        d.text((60, y), desc, fill="black", font=f_body)
        d.text((1050, y), f"{amt}.00", fill="black", font=f_body); y += 55
    y += 30
    for label, val in (("Taxable Value", taxable), ("GST (18%)", tax), ("Invoice Total", total)):
        prefix = ">> " if label == "Invoice Total" else ""
        d.text((60, y), prefix + label, fill="black", font=f_body)
        d.text((1050, y), f"{val}.00", fill="black", font=f_body); y += 60
    d.text((60, H - 60), "Demo sample — not a real invoice.", fill="gray", font=f_small)
    img.save(OUT / f"{name}.png")
    print("wrote", name)


def main() -> None:
    valid = "37AAAPL1234C1Z"  # + check digit computed below
    # Check digit for this body (same algorithm as src/billproof/gstin.py)
    chars = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    factor, total = 2, 0
    for ch in reversed(valid):
        p = factor * chars.index(ch)
        factor = 1 if factor == 2 else 2
        total += p // 36 + p % 36
    gstin = valid + chars[(36 - (total % 36)) % 36]
    print("supplier GSTIN:", gstin)

    render("clean-1", gstin=gstin, inv_no="INV-1001",
           lines=[("Item A", 1000), ("Item B", 2000)], taxable=3000, tax=540, total=3540)
    render("clean-2", gstin=gstin, inv_no="INV-1002",
           lines=[("Item C", 4500), ("Item D", 1250), ("Item E", 750)], taxable=6500, tax=1170, total=7670)
    render("tampered-total", gstin=gstin, inv_no="INV-1003",
           lines=[("Item A", 1000), ("Item B", 2000)], taxable=3000, tax=540, total=35400)
    render("bad-gstin", gstin=gstin[:-1] + ("0" if gstin[-1] != "0" else "1"), inv_no="INV-1004",
           lines=[("Item A", 1000), ("Item B", 2000)], taxable=3000, tax=540, total=3540)
    render("inflated-line", gstin=gstin, inv_no="INV-1005",
           lines=[("Item A", 19000), ("Item B", 2000)], taxable=3000, tax=540, total=3540)
    render("consistent-tamper", gstin=gstin, inv_no="INV-1006",
           lines=[("Item A", 15000), ("Item B", 2000)], taxable=17000, tax=3060, total=20060)


if __name__ == "__main__":
    main()
