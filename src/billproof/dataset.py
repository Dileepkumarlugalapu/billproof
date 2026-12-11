"""Seeded synthetic invoices and tamper injections (field level).

Evaluation on this dataset measures the deterministic checks only.
OCR error rates on real phone photos are NOT simulated here and must
be measured on-device in Round 2 — do not quote these numbers as
end-to-end accuracy.
"""
from __future__ import annotations

import random

from .checks import Invoice
from .gstin import compute_check_digit

PAN_TYPES = "ABCFGHLJPTK"


def make_gstin(rng: random.Random, state: str = "37") -> str:
    first14 = (
        state
        + "".join(rng.choices("ABCDEFGHIJKLMNOPQRSTUVWXYZ", k=3))
        + rng.choice(PAN_TYPES)
        + rng.choice("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
        + "".join(rng.choices("0123456789", k=4))
        + rng.choice("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
        + rng.choice("123456789")  # entity digit
        + "Z"
    )
    assert len(first14) == 14
    return first14 + compute_check_digit(first14)


def _tax18(taxable_paise: int) -> int:
    return (taxable_paise * 18 + 50) // 100  # 18% GST, rounded


def make_clean_invoice(rng: random.Random, gstin: str, number: str) -> Invoice:
    lines = tuple(rng.randrange(10_000, 500_000) for _ in range(rng.randrange(2, 5)))
    taxable = sum(lines)
    tax = _tax18(taxable)
    return Invoice(
        supplier_gstin=gstin,
        invoice_number=number,
        line_amounts_paise=lines,
        taxable_paise=taxable,
        tax_paise=tax,
        total_paise=taxable + tax,
    )


def tamper_edit_total(inv: Invoice, rng: random.Random) -> Invoice:
    bump = rng.randrange(10_000, 100_000)
    return Invoice(**{**inv.__dict__, "total_paise": inv.total_paise + bump})


def tamper_inflate_line(inv: Invoice, rng: random.Random) -> Invoice:
    lines = list(inv.line_amounts_paise)
    lines[0] += rng.randrange(10_000, 100_000)
    return Invoice(**{**inv.__dict__, "line_amounts_paise": tuple(lines)})


def tamper_bad_gstin_checksum(inv: Invoice, rng: random.Random) -> Invoice:
    g = inv.supplier_gstin
    alt = rng.choice([c for c in "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ" if c != g[-1]])
    return Invoice(**{**inv.__dict__, "supplier_gstin": g[:-1] + alt})


def tamper_consistent(inv: Invoice, rng: random.Random) -> Invoice:
    """Inflate a line and recompute taxable/tax/total consistently.

    Internally consistent fakes are a KNOWN blind spot of field-level
    checks; the evaluation reports this class separately, never hides it.
    """
    lines = list(inv.line_amounts_paise)
    lines[0] += rng.randrange(10_000, 100_000)
    taxable = sum(lines)
    tax = _tax18(taxable)
    return Invoice(
        supplier_gstin=inv.supplier_gstin,
        invoice_number=inv.invoice_number,
        line_amounts_paise=tuple(lines),
        taxable_paise=taxable,
        tax_paise=tax,
        total_paise=taxable + tax,
    )


TAMPERERS = {
    "edit_total": tamper_edit_total,
    "inflate_line_only": tamper_inflate_line,
    "bad_gstin_checksum": tamper_bad_gstin_checksum,
    "consistent_tamper": tamper_consistent,
}
