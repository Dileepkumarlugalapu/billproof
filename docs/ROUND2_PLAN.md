# BillProof — Round 2 plan & roadmap

Written so that work starts the day shortlisting is announced, without
re-deciding scope under deadline pressure. Assumes a solo builder.
Replace the bracketed assumptions with the official Round-2 brief on
arrival — the first task below is reading it.

## 0. Decision gates (before building anything)

| Gate | Question | If yes / if no |
|---|---|---|
| G0 | Official deadline ≥ 3 days away? | No → cut to demo-video of current web prototype only; do not start an APK |
| G1 | Artifact = APK required? | Yes → Android path (Phase B). No (web/video/repo accepted) → Web path (Phase A) |
| G2 | Physical Android device available for testing? | No → emulator only; state that limitation in submission |
| G3 | Cloud APIs allowed? | Default plan assumes **no** (bundled ML Kit / vendored Tesseract). Use cloud only if rules explicitly allow and a fallback exists offline |

## Phase A — Web path (if web/video artifact accepted) · ~2 days

1. Self-hosted OCR already vendored (`demo/vendor/`, local-first, CDN fallback).
   Verify in a real phone browser over HTTPS (Pages decision revisited
   only if the brief wants a live link; otherwise localhost + video).
2. Real-capture measurement: printed samples → phone photos →
   `docs/PHASE2_WORKSHEET.md` filled (≥12). Tune extraction only from
   those failures; keep human-confirm fields.
3. Persisted passport/registry already in demo (localStorage v1).
   Add passport **anchor publication**: commit head hash to
   `docs/ANCHOR.txt` at freeze time.
4. 90-second demo video script (below) + backup screenshots for every shot.

## Phase B — Android path (if APK required) · ~3 days + setup

0. Setup (half day): install Android SDK (check disk ≥15 GB free first),
   create emulator or pair a physical device (`adb devices` must show it).
1. Kotlin app skeleton: CameraX preview/capture with permission flow,
   retake guidance overlay.
2. Port core checks 1:1 from `src/billproof` (GSTIN checksum, paise
   arithmetic, duplicate registry in Room/SQLite) — same test vectors.
3. OCR: **bundled** ML Kit Text Recognition (offline, no Play Services
   download). Map text **blocks by label** (GSTIN/Taxable/GST/Total),
   never by amount order. Fields editable before checks.
4. Passport: SHA-256 chain + Android Keystore HMAC signing of each record
   head (mitigates the unkeyed-forgery residual). Export JSON + anchor.
5. On-device test: printed samples → photos → extraction/verdict table
   (same worksheet format). Fix only measured failures.
6. Optional spike, only if ahead of schedule: torch-pair capture with
   kill criteria (≥8/10 pasted-digit detections, ≤2 false highlights
   on clean bills) — otherwise drop silently.

## Demo script (90 seconds, either path)

1. (0:00) Printed clean GST invoice on desk. "BillProof checks it on-device."
2. (0:15) Capture → OCR fields appear → Run checks → **NO ANOMALY**.
3. (0:35) Auditor persona edits the printed total (pre-prepared tampered
   sheet swapped in, or digit covered live). Capture → **ANOMALY**:
   "taxable + tax = ₹3,540, printed total is ₹35,400" highlighted on total.
4. (0:55) Passport export → Verify → tamper a copy → **CHAIN INVALID seq 1**.
5. (1:10) Bad-GSTIN sheet → checksum flag. Close on limitations:
   "flags anomalies for human review; consistent fakes need portal/QR
   verification — that's the roadmap, not a claim."
6. Backup: screenshots of every state; if live OCR fails under room
   light, cut to backup stills labelled as such. Never fake a live run.

## Risk register

| Risk | Mitigation already in plan |
|---|---|
| OCR fails on real photos (internet test: 29–79% conf.) | Human-confirm fields; measure on captures before claiming accuracy |
| Consistent tamper passes checks (0/200) | Stated everywhere; optional e-invoice signed-QR verification spike only with samples + certs verified |
| Unkeyed passport forgery | External anchor now; Keystore HMAC in Android path |
| Deadline shorter than build | G0 cut rule: ship web demo video, no APK promises |
| Web OCR offline claim | Web demo vendors its engine locally; airplane-mode claim reserved for Android ML Kit build only |

## Submission checklist (Round 2)

- [ ] Fresh-clone verification: Python tests, evaluation, demo smoke test, no console errors
- [ ] README numbers all reproduce (real-capture table included, simulations labelled)
- [ ] Links open for anyone (repo public; video unlisted/public per brief)
- [ ] Anchor head hash published (`docs/ANCHOR.txt`) after final passport run
- [ ] Submit ≥1 day before deadline; track choice re-confirmed (change allowed until submit per Round-1 text — verify for Round 2)
