# BillProof — Round 1 Idea Submission (iQOO Hackathon, FinTech and Commerce)

**Project name:** BillProof: Camera-First GST Invoice Anomaly Triage for Indian Merchants
**Track:** FinTech and Commerce
**Round 1 status:** Idea submitted. Prototype build in progress (below); nothing in this repo claims a production app yet.

## Build status — prototype v0.2 (implemented and tested)

- `src/billproof/gstin.py` — GSTIN format + mod-36 checksum (GSTN sample algorithm; reference vector `12AAACI1681G1Z0` valid).
- `src/billproof/checks.py` — deterministic checks: GSTIN, line-sum vs taxable, taxable+tax vs total (₹1 round-off tolerance), duplicate invoice registry. Money is integer paise.
- `src/billproof/passport.py` — SHA-256 hash-chained passport; `verify_chain()` pinpoints edited records. Hashing is **unkeyed**: an editor who recomputes every hash can forge a chain, so publish the head hash as an external anchor (demo shows/copies it and can verify imports against a supplied anchor) — any rewrite then mismatches the anchor.
- `src/billproof/dataset.py` + `evaluate.py` — seeded synthetic invoices with tamper injections. **Field-level results only** (exact extracted fields; OCR accuracy on real photos is Round-2 on-device work):

```
clean false positives: 0/200
edit_total             detected 200/200
inflate_line_only      detected 200/200
bad_gstin_checksum     detected 200/200
consistent_tamper      detected 0/200   <- known blind spot, by design documented
duplicate_invoice      detected 200/200
```

- `demo/index.html` — phone-web prototype: live camera capture, sample invoices, same checks in JavaScript (checksum verified against the same reference vectors), passport JSON export.
- `samples/` — printable generated invoices (`gen_samples.py`, needs Pillow) + browser OCR via Tesseract.js (first run downloads the engine once; extracted fields stay editable for human confirmation). Measured on the 6 generated pristine samples with Node Tesseract.js: GSTIN + invoice number + amount order extracted correctly **6/6** (OCR confidence 86–88%), and OCR→checks end-to-end caught tampered-total, inflated-line and bad-GSTIN while the consistent tamper passed (known blind spot). **This is not messy-photo accuracy** — phone-photo OCR rates remain Round-2 measurement work (Android build uses bundled on-device ML Kit).

Run everything (stdlib only, Python 3.10+):

```bash
PYTHONPATH=src python3 -m unittest discover -s tests -v
PYTHONPATH=src python3 -m billproof.evaluate --seed 7 --n 200
python3 -m http.server 8765                     # repo root; demo at http://localhost:8765/demo/
```

**Phase 2 lab simulation (OCR on degraded renders, Tesseract.js):** glare/jpeg45/lowlight/perspective 6/6 all-fields; blur+noise 5/6; rotate8 broke token extraction (0/6 GSTIN) until extraction was made label-anchored → GSTIN 6/6, invoice 5/6. Simulations are **not** real photos — real-capture protocol and worksheet: `docs/PHASE2_WORKSHEET.md`, printable sheets: `samples/print.html`.

**Phase 3 hardening (measured):** hard grayscale+threshold preprocessing was tested and **rejected** — OCR all-fields dropped to 0/6 on rotate/lowlight/blur vs 3–6/6 raw, so the demo OCRs the raw capture. Passport now uses canonical sorted-key hashing identical to the Python core (cross-language verified: Python fixture verifies in JS; edits at seq 1 and 2 detected), with in-demo verify / tamper-test / import-verify. Consistent-tamper limitation is shown under every verdict.

**Pre-Round-2 hardening:** passport + duplicate registry persist in localStorage; OCR engine vendored locally (`demo/vendor/`, 17 MB, Apache-2.0 — see `demo/vendor/NOTICE.md`, CDN fallback only); amount extraction is label-based v2 (pristine samples 6/6 all-fields; rotate8 3/6; unseen internet layouts still fail mapping — human confirmation remains mandatory). Full build plan with decision gates for shortlisting day: `docs/ROUND2_PLAN.md`.

Next (Round 2): real phone-photo evaluation (Phase 2 worksheet), Android shell (CameraX + bundled ML Kit OCR) if the artifact requires an APK, optional torch-pair spike only if it passes its pre-set detection bar.

## Problem — who has it

Small Indian traders, SME accountants and buyers who release supplier payments receive printed GST invoices and bank statements whose amounts, GSTINs or totals may have been quietly edited — supporting wrongful input-tax-credit claims, payment disputes or credit applications. Verification today is manual, delayed, or skipped entirely, especially in low-connectivity shops where a CA review is impractical before money moves.

## What the app does

1. The user points the phone camera at the **printed** document at the counter.
2. On-device OCR reads the invoice fields.
3. Deterministic checks run: GSTIN format/checksum, line-item + GST arithmetic vs printed total, duplicate invoice numbers.
4. The exact inconsistent field is highlighted with a plain-language reason.
5. Output is **"anomaly — review this"**, never "fraud proved." A tamper-evident, hash-chained passport (capture hash → fields → checks → verdict) is generated locally for the human decision-maker.

## What the phone does (phone-central, not decorative)

- **Camera:** live capture of physical paper; optional paired torch-on/torch-off capture planned to expose pasted-over digits by their different reflection — a laptop PDF upload cannot replicate counter capture.
- **On-device AI:** bundled ML Kit OCR and all checks run on-device in airplane mode; financial documents never leave the phone.

## Why it fits the scoring

- **Innovation (25):** invoice as a verifiable evidence object (passport) plus planned torch-pair reflection capture, instead of generic OCR-to-chatbot.
- **Mobile relevance (25):** camera + on-device AI are the sensing and inference core; the demo is a physical paper document at a shop counter.
- **Feasibility (25):** deliberately narrow — standard Android camera + bundled on-device ML Kit, deterministic checks, no payments integration, no cloud API, no claims beyond anomaly flagging. Buildable within the hackathon window; seeded clean/tampered sample set with published false-positive/false-negative counts is part of the plan.
- **Real-world impact (25):** catches billing errors and edited invoices before payment is released or ITC is filed; privacy-preserving for financial documents in low-connectivity settings.

## Honest limitations (by design)

- Flags likely anomalies for human review; does not certify documents or prove fraud.
- OCR and checksum logic will be measured on messy phone photos, not only clean scans.
- No payments, lending or filing integration in scope.

## Team's own work statement

This is an original team concept for this hackathon. Links in the submission form open for anyone with the link.
