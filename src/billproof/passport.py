"""Tamper-evident evidence passport: a hash chain over scan records.

Each record binds the previous hash, so editing any earlier record is
detectable via ``verify_chain``. This proves internal consistency of
the log only — not that the underlying document is genuine.
"""
from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, field

GENESIS = "0" * 64


def _canonical(obj: dict) -> bytes:
    return json.dumps(obj, sort_keys=True, separators=(",", ":")).encode()


@dataclass
class Passport:
    records: list[dict] = field(default_factory=list)

    def append(self, *, captured_at: str, image_sha256: str, invoice: dict, findings: list[str]) -> dict:
        prev = self.records[-1]["hash"] if self.records else GENESIS
        record = {
            "seq": len(self.records) + 1,
            "prev_hash": prev,
            "captured_at": captured_at,
            "image_sha256": image_sha256,
            "invoice": invoice,
            "findings": findings,
        }
        record["hash"] = hashlib.sha256(_canonical(record)).hexdigest()
        self.records.append(record)
        return record

    def verify_chain(self) -> tuple[bool, int | None]:
        """Return (ok, first_invalid_seq). Editing any record breaks its hash."""
        prev = GENESIS
        for record in self.records:
            body = {k: v for k, v in record.items() if k != "hash"}
            if body.get("prev_hash") != prev:
                return False, record["seq"]
            if hashlib.sha256(_canonical(body)).hexdigest() != record["hash"]:
                return False, record["seq"]
            prev = record["hash"]
        return True, None

    def to_json(self) -> str:
        return json.dumps(self.records, indent=2, sort_keys=True)
