# Phase 2 — Real-photo test worksheet

Goal: measure OCR extraction + checks on **real phone photos of printed
samples** (not lab simulations). Target: at least 12 captures.

## Lab simulation results (done, for reference only)

Generated messy variants (`samples/gen_messy.py`, Tesseract.js OCR):

| Condition | GSTIN | Invoice | Amounts exact | All fields |
|---|---|---|---|---|
| pristine (samples) | 6/6 | 6/6 | 6/6 | 6/6 |
| blur_noise | 5/6 | 6/6 | 6/6 | 5/6 |
| glare | 6/6 | 6/6 | 6/6 | 6/6 |
| jpeg45 | 6/6 | 6/6 | 6/6 | 6/6 |
| lowlight | 6/6 | 6/6 | 6/6 | 6/6 |
| perspective | 6/6 | 6/6 | 6/6 | 6/6 |
| rotate8 (old extraction) | 0/6 | 0/6 | 3/6 | 0/6 |
| rotate8 (label-anchored fix) | 6/6 | 5/6 | — | — |

Simulation ≠ real photos. The rotate8 row is why extraction is now
label-anchored in `demo/index.html`.

## Capture protocol (your phone)

1. Print `samples/print.html` (A4, 100%).
2. Photograph each printed sheet twice — once straight/close, once messy:
   angled, tube-light glare, low light, phone rotated ~10°, or sheet
   crumpled then smoothed flat. Minimum useful set: clean-1, tampered-total,
   bad-gstin × {straight, messy} = 6; add the rest if time allows.
3. Save photos as `P2-<sample>-<condition>.jpg` (e.g. `P2-clean-1-glare.jpg`).
4. Copy them to `captures/` in this repo (git-ignored), open the demo
   (`python3 -m http.server 8765` from repo root → `/demo/`), upload each
   photo, Read OCR, correct nothing first, Run checks, fill the table.

## Results table (fill in)

| # | Photo file | Sample | Condition | GSTIN ok? | Invoice ok? | Amounts ok? | Verdict correct? | Notes |
|---|---|---|---|---|---|---|---|---|
| 1 | | | | | | | | |
| 2 | | | | | | | | |
| 3 | | | | | | | | |
| 4 | | | | | | | | |
| 5 | | | | | | | | |
| 6 | | | | | | | | |

Expected verdicts: clean-1/clean-2 → NO ANOMALY · tampered-total →
ANOMALY (total) · bad-gstin → ANOMALY (GSTIN) · inflated-line →
ANOMALY (taxable) · consistent-tamper → NO ANOMALY (blind spot).

When ≥12 rows are filled, summarize: extraction rate per field,
verdict accuracy, worst condition — and paste the summary into README.
