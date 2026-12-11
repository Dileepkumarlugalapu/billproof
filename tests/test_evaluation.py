import unittest

from billproof.evaluate import evaluate


class TestEvaluation(unittest.TestCase):
    def test_field_level_expectations(self):
        r = evaluate(seed=7, n=50)
        self.assertEqual(r["clean_false_positives"], 0)
        for name in ("edit_total", "inflate_line_only", "bad_gstin_checksum", "duplicate_invoice"):
            self.assertEqual(r["classes"][name], 50, name)
        # Documented blind spot: fully consistent tamper passes internal checks.
        self.assertEqual(r["classes"]["consistent_tamper"], 0)


if __name__ == "__main__":
    unittest.main()
