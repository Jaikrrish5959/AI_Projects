# 08 — OCR Text Extraction

Extract text from images using Tesseract OCR and save results to a file.

## What It Does

- Reads an image file (e.g., `TEST3.jpg`)
- Extracts all text content using Tesseract OCR
- Prints the extracted text to the console
- Appends the text to `New.txt` for persistent storage

## Tech Stack

- **Tesseract OCR** (via pytesseract) — Optical character recognition
- **Pillow** — Image loading

## Project Structure

```
08-ocr-text-extraction/
├── src/
│   └── ocr_extract.py          # Main OCR script
└── data/
    ├── TEST1.jpg                # Sample test image
    ├── TEST2.jpg                # Sample test image
    └── TEST3.jpg                # Sample test image
```

## How to Run

```bash
pip install pytesseract Pillow
python src/ocr_extract.py
```

> **Prerequisites:**
> - Install [Tesseract OCR](https://github.com/tesseract-ocr/tesseract) on your system
> - Update the `tesseract_cmd` path in the script if needed
