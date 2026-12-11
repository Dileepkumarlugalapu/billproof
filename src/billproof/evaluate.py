"""Field-level evaluation of the deterministic checks on seeded data.

Run: PYTHONPATH=src python3 -m billproof.evaluate [--seed 7] [--n 200]

Scope honesty: inputs are exact extracted fields, so this measures
check logic only. OCR accuracy on real photos is Round-2 work.
"""
from __future__ import annotations

import argparse
import random

from .checks import DuplicateRegistry, run_checks
from .dataset import TAMPERERS, make_clean_invoice, make_gstin


def evaluate(seed: int = 7, n: int = 200) -> dict:
    rng = random.Random(seed)
    gstin = make_gstin(rng)

    # Clean invoices: false-positive rate (fresh registry per invoice,
    # unique numbers so duplicates never fire here).
    clean_flagged = 0
    for i in range(n):
        inv = make_clean_invoice(rng, gstin, f"INV-{i:04d}")
        if run_checks(inv, DuplicateRegistry()):
            clean_flagged += 1

    results: dict = {
        "seed": seed,
        "n_per_class": n,
        "clean_false_positives": clean_flagged,
        "classes": {},
    }

    for name, tamper in TAMPERERS.items():
        detected = 0
        for i in range(n):
            base = make_clean_invoice(rng, gstin, f"INV-{i:04d}")
            bad = tamper(base, rng)
            if run_checks(bad, DuplicateRegistry()):
                detected += 1
        results["classes"][name] = detected

    # Duplicate class: same invoice presented twice to one registry.
    dup_detected = 0
    for i in range(n):
        inv = make_clean_invoice(rng, gstin, f"INV-{i:04d}")
        registry = DuplicateRegistry()
        run_checks(inv, registry)
        if run_checks(inv, registry):
            dup_detected += 1
    results["classes"]["duplicate_invoice"] = dup_detected
    return results


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=7)
    parser.add_argument("--n", type=int, default=200)
    args = parser.parse_args()
    r = evaluate(args.seed, args.n)
    print(f"BillProof field-level evaluation (seed={r['seed']}, n={r['n_per_class']} per class)")
    print(f"clean false positives: {r['clean_false_positives']}/{r['n_per_class']}")
    for name, detected in r["classes"].items():
        print(f"{name:22s} detected {detected}/{r['n_per_class']}")


if __name__ == "__main__":
    main()
