# Phase 2 — Internet sample images (unseen layouts)

Purpose: stress the OCR extraction on invoice **photographs it was never
tuned on** (our generated GST layout). Images downloaded 2026-12-11 from
Wikimedia Commons for **local testing only** — not redistributed in this
repo (`samples/internet/` is git-ignored). OCR: Tesseract.js (Node),
extraction = the demo's label-anchored logic.

## Sources

| Local file | Wikimedia Commons title | Author | License |
|---|---|---|---|
| `invoice-frkstyle.jpg` | File:Invoice.jpg | frkstyle (Flickr) | CC BY 2.0 |
| `bill-hotel-eden-roc.jpg` | File:Bill hotel eden roc andorra 01.jpg | Joxemai | CC BY-SA 3.0 |
| `bill-perfumeria.jpg` | File:Bill perfumeria andorra 001.jpg | Joxemai | CC BY-SA 3.0 |
| `paid-bill-coffee.jpg` | File:Paid bill for coffee.jpg | Kritzolina | CC BY-SA 4.0 |
| `parcelforce-invoice.jpg` | File:Parcelforce Import Charge Invoice.jpg | (Commons) | Public domain (ineligible) — photo taken with Vivo S1 Pro per Commons categories |
| `dairymans-1925.jpg` | File:Dairymans League Co-Operative Association, Inc.jpg | Jewish Historical Society of the Upper Midwest (Flickr Commons) | Public domain |

## Results (measured)

| Image | OCR conf. | Text readable? | GSTIN found | Invoice no. found | Amounts (##.##) found |
|---|---|---|---|---|---|
| invoice-frkstyle.jpg | 29% | Poorly | No (non-Indian doc) | No | 0 |
| bill-hotel-eden-roc.jpg | 47% | Partially (Catalan hotel bill) | No | No | 0 |
| bill-perfumeria.jpg | 79% | Yes (shop bill, ES) | No | No | 0 |
| paid-bill-coffee.jpg | 31% | Garbled (EXIF-rotated photo; browsers auto-rotate, raw-file OCR does not) | No | No | 0 |
| parcelforce-invoice.jpg | 79% | Yes (UK import invoice) | No | No | 3 |
| dairymans-1925.jpg | 61% | Partially (1925 typed invoice) | No | No | 0 |

## Interpretation (do not oversell)

- Genuine photos score **29–79%** OCR confidence vs 86–93% on our pristine
  renders. Photo conditions dominate.
- Our field mapping is tuned to the generated Indian GST layout
  (label-anchored GSTIN, amounts in lines→taxable→tax→total order).
  Unseen layouts mostly fail that mapping even when OCR text is legible
  (perfumeria, parcelforce). Amounts in other decimal formats
  (e.g. `12,00`) are also missed by the `##.##` pattern.
- This confirms the design: **OCR pre-fills, human confirms/corrects**
  before checks run. The Android build must map ML Kit text blocks per
  field label, not assume amount order — and must be measured on real
  Indian GST invoice photos (see `PHASE2_WORKSHEET.md`) before any
  accuracy claim.
