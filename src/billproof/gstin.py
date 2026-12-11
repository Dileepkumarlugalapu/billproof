"""GSTIN format + checksum validation.

Checksum algorithm: GSTN portal sample code (mod-36, factors 2/1
alternating from the right over the first 14 characters), as published
in the MIT-licensed ``gstin-validator`` reference implementation.
Reference test vector: ``12AAACI1681G1Z0`` is valid.
"""
from __future__ import annotations

import re

_CHARS = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
# State (2) + PAN (5 letters, PAN-type letter, 1 letter, 4 digits, 1 letter)
# + entity (1) + Z (1) + check (1). Mirrors the reference pattern.
_GSTIN_RE = re.compile(
    r"^([0-2][0-9]|[3][0-8])[A-Z]{3}[ABCFGHLJPTK][A-Z]\d{4}[A-Z][A-Z0-9][Z][A-Z0-9]$"
)


def normalize(raw: str) -> str:
    """Uppercase and strip spaces/hyphens (common OCR artefacts)."""
    return "".join(ch for ch in raw.upper() if ch.isalnum())


def compute_check_digit(first14: str) -> str:
    """Check character for the first 14 characters of a GSTIN."""
    factor = 2
    total = 0
    for ch in reversed(first14):
        product = factor * _CHARS.index(ch)
        factor = 1 if factor == 2 else 2
        total += product // 36 + product % 36
    return _CHARS[(36 - (total % 36)) % 36]


def validate(raw: str) -> list[str]:
    """Return a list of failure reasons; empty list means valid."""
    gstin = normalize(raw)
    if len(gstin) != 15:
        return [f"GSTIN length {len(gstin)} != 15"]
    if not _GSTIN_RE.match(gstin):
        return ["GSTIN format invalid (state/PAN/entity/Z structure)"]
    expected = compute_check_digit(gstin[:14])
    if gstin[14] != expected:
        return [f"GSTIN checksum invalid (expected {expected}, got {gstin[14]})"]
    return []


def is_valid(raw: str) -> bool:
    return not validate(raw)
