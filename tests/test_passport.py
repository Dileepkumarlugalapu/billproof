import hashlib
import unittest

from billproof.passport import Passport


def _passport() -> Passport:
    p = Passport()
    for i in range(3):
        p.append(
            captured_at=f"2026-12-11T10:0{i}:00+05:30",
            image_sha256=hashlib.sha256(f"img{i}".encode()).hexdigest(),
            invoice={"invoice_number": f"INV-{i}", "total_paise": 1180_00 + i},
            findings=[],
        )
    return p


class TestPassport(unittest.TestCase):
    def test_intact_chain_verifies(self):
        ok, bad_seq = _passport().verify_chain()
        self.assertTrue(ok)
        self.assertIsNone(bad_seq)

    def test_edited_record_detected_at_seq(self):
        p = _passport()
        p.records[1]["invoice"]["total_paise"] = 999_00
        ok, bad_seq = p.verify_chain()
        self.assertFalse(ok)
        self.assertEqual(bad_seq, 2)

    def test_edited_hash_detected(self):
        p = _passport()
        p.records[0]["hash"] = "f" * 64
        ok, bad_seq = p.verify_chain()
        self.assertFalse(ok)
        self.assertEqual(bad_seq, 1)


if __name__ == "__main__":
    unittest.main()
