import random
import unittest

from billproof.checks import DuplicateRegistry, Invoice, run_checks
from billproof.dataset import make_clean_invoice, make_gstin


class TestChecks(unittest.TestCase):
    def setUp(self):
        self.rng = random.Random(42)
        self.gstin = make_gstin(self.rng)
        self.clean = make_clean_invoice(self.rng, self.gstin, "INV-0001")

    def test_clean_has_no_findings(self):
        self.assertEqual(run_checks(self.clean, DuplicateRegistry()), [])

    def test_total_tamper_flagged_on_total(self):
        bad = Invoice(**{**self.clean.__dict__, "total_paise": self.clean.total_paise + 5000_00})
        fields = {f.field for f in run_checks(bad, DuplicateRegistry())}
        self.assertIn("total", fields)

    def test_line_tamper_flagged_on_taxable(self):
        lines = list(self.clean.line_amounts_paise)
        lines[0] += 1000_00
        bad = Invoice(**{**self.clean.__dict__, "line_amounts_paise": tuple(lines)})
        fields = {f.field for f in run_checks(bad, DuplicateRegistry())}
        self.assertIn("taxable", fields)

    def test_round_off_within_one_rupee_passes(self):
        ok = Invoice(**{**self.clean.__dict__, "total_paise": self.clean.total_paise + 50})
        self.assertEqual(run_checks(ok, DuplicateRegistry()), [])

    def test_duplicate_second_scan_flagged(self):
        registry = DuplicateRegistry()
        self.assertEqual(run_checks(self.clean, registry), [])
        fields = {f.field for f in run_checks(self.clean, registry)}
        self.assertIn("invoice_number", fields)

    def test_bad_gstin_flagged(self):
        bad = Invoice(**{**self.clean.__dict__, "supplier_gstin": "12AAACI1681G1Z1"})
        fields = {f.field for f in run_checks(bad, DuplicateRegistry())}
        self.assertIn("supplier_gstin", fields)


if __name__ == "__main__":
    unittest.main()
