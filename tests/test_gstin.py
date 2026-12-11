import unittest

from billproof.gstin import compute_check_digit, is_valid, validate


class TestGstin(unittest.TestCase):
    def test_reference_vector_valid(self):
        # Published example: gstin-validator README (checksum per GSTN sample code).
        self.assertTrue(is_valid("12AAACI1681G1Z0"))
        self.assertEqual(compute_check_digit("12AAACI1681G1Z"), "0")

    def test_bad_state_invalid(self):
        self.assertFalse(is_valid("47AAACI1681G1Z0"))

    def test_flipped_checksum_invalid(self):
        self.assertFalse(is_valid("12AAACI1681G1Z1"))
        self.assertTrue(any("checksum" in r for r in validate("12AAACI1681G1Z1")))

    def test_normalization_lowercase_and_spaces(self):
        self.assertTrue(is_valid("12aaaci1681g1z0"))
        self.assertTrue(is_valid("12AAACI 1681G1Z0"))

    def test_wrong_length_invalid(self):
        self.assertFalse(is_valid("12AAACI1681G1Z"))


if __name__ == "__main__":
    unittest.main()
