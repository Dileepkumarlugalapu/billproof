# Vendored OCR engine (demo/vendor)

Files in this directory are unmodified copies used so the web demo runs
its OCR engine locally (CDN is fallback only):

- `tesseract.min.js`, `worker.min.js` — tesseract.js 5.1.1, Apache License 2.0
  (https://github.com/naptha/tesseract.js)
- `core/tesseract-core-*-lstm.{js,wasm}` — tesseract.js-core, Apache License 2.0
  (https://github.com/naptha/tesseract.js-core)
- `lang/eng.traineddata.gz` — English LSTM language data (tessdata 4.0.0),
  Apache License 2.0 (https://github.com/tesseract-ocr/tessdata)

BillProof's own code remains under the MIT License in `../../LICENSE`.
Sample invoice photos under `samples/internet/` are NOT committed to this
repo (see `../../docs/PHASE2_INTERNET_SAMPLES.md` for sources/licenses).
