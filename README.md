# testrepo

## Make scanned Sanskrit PDFs selectable

This repo includes a small helper script to run OCR on scanned PDFs so the text becomes selectable/searchable. It uses `ocrmypdf` with the Sanskrit language pack (`san`).

### Prerequisites

Install OCRmyPDF and the Sanskrit language data for Tesseract:

```bash
# Ubuntu/Debian example
sudo apt-get install -y ocrmypdf tesseract-ocr tesseract-ocr-san
```

### Usage

```bash
python3 ocr_pdf.py input.pdf output-ocr.pdf
```

Optional flags:

```bash
python3 ocr_pdf.py input.pdf output-ocr.pdf \
  --language san \
  --jobs 4 \
  --skip-text \
  --rotate-pages
```

Notes:
- Use `--jobs` to speed up OCR on multi-core machines.
- Use `--skip-text` if some pages already contain selectable text.
- Sanskrit language data is required; verify `tesseract-ocr-san` is installed.
