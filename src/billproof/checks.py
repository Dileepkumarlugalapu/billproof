"""Deterministic invoice checks. Money is integer paise (1 rupee = 100).

Verdict language is deliberate: checks emit "anomaly" findings for human
review. Nothing here proves forgery — a fully recomputed, internally
consistent fake invoice passes these checks (see dataset evaluation).
"""
from __future__ import annotations

from dataclasses import dataclass, field

from . import gstin

# Allow one-rupee rounding on invoice totals.
ROUND_OFF_TOLERANCE_PAISE = 100


@dataclass(frozen=True)
class Invoice:
    supplier_gstin: str
    invoice_number: str
    line_amounts_paise: tuple[int, ...]
    taxable_paise: int
    tax_paise: int
    total_paise: int


@dataclass(frozen=True)
class Finding:
    field: str
    reason: str


@dataclass
class DuplicateRegistry:
    """Remembers invoice numbers already seen per supplier GSTIN."""

    seen: set[tuple[str, str]] = field(default_factory=set)

    def check_and_register(self, inv: Invoice) -> Finding | None:
        key = (gstin.normalize(inv.supplier_gstin), inv.invoice_number.strip().upper())
        if key in self.seen:
            return Finding("invoice_number", f"duplicate invoice {inv.invoice_number} for supplier")
        self.seen.add(key)
        return None


def run_checks(inv: Invoice, registry: DuplicateRegistry | None = None) -> list[Finding]:
    findings: list[Finding] = []

    for reason in gstin.validate(inv.supplier_gstin):
        findings.append(Finding("supplier_gstin", reason))

    lines_total = sum(inv.line_amounts_paise)
    if lines_total != inv.taxable_paise:
        findings.append(
            Finding(
                "taxable",
                f"line items sum to {lines_total} paise, taxable value is {inv.taxable_paise} paise",
            )
        )

    expected_total = inv.taxable_paise + inv.tax_paise
    if abs(inv.total_paise - expected_total) > ROUND_OFF_TOLERANCE_PAISE:
        findings.append(
            Finding(
                "total",
                f"taxable + tax = {expected_total} paise, printed total is {inv.total_paise} paise",
            )
        )

    if not inv.invoice_number.strip():
        findings.append(Finding("invoice_number", "invoice number missing"))

    if registry is not None:
        dup = registry.check_and_register(inv)
        if dup is not None:
            findings.append(dup)

    return findings


def verdict(findings: list[Finding]) -> str:
    return "ANOMALY — review this" if findings else "NO ANOMALY FOUND BY CHECKS"
