# 07 — License Plate Reader

Automatic Number Plate Recognition (ANPR) using contour detection and Tesseract OCR.

## What It Does

1. Reads a car image (`car1.JPG`)
2. Converts to grayscale and applies Canny edge detection
3. Finds contours and isolates the license plate region (4-corner contour)
4. Applies thresholding and bilateral filtering to clean the plate image
5. Extracts text from the plate using **Tesseract OCR**
6. Displays the result with the detected plate highlighted and text overlay

## Tech Stack

- **OpenCV** — Edge detection, contour analysis, image preprocessing
- **Tesseract OCR** (via pytesseract) — Text extraction
- **NumPy** — Array operations

## Project Structure

```
07-license-plate-reader/
└── src/
    └── plate_reader.py         # Main ANPR script
```

## How to Run

```bash
pip install opencv-python pytesseract numpy
python src/plate_reader.py
```

> **Prerequisites:**
> - Install [Tesseract OCR](https://github.com/tesseract-ocr/tesseract) on your system
> - Update the `tesseract_cmd` path in the script if needed
> - Place a car image named `car1.JPG` in the working directory
