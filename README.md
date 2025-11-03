# OCR (Optical Character Recognition) Project

This project provides a simple implementation of OCR (Optical Character Recognition) using Python, OpenCV, and Tesseract.

## Features

- Image preprocessing using OpenCV
- Text extraction using Tesseract OCR
- Support for various image formats
- Basic error handling

## Requirements

- Python 3.7+
- OpenCV (cv2)
- Tesseract OCR
- pytesseract
- NumPy
- Pillow (PIL)

## Installation

1. Install Python dependencies:
   ```
   pip install -r requirements.txt
   ```

2. Install Tesseract OCR:
   - Windows: Download and install from https://github.com/UB-Mannheim/tesseract/wiki
   - Linux: `sudo apt install tesseract-ocr`
   - macOS: `brew install tesseract`

## Usage

1. Place your image in the project directory
2. Update the image path in `main.py`
3. Run the script:
   ```
   python main.py
   ```

## Project Structure

- `main.py` - Main script containing OCR functionality
- `requirements.txt` - Python package dependencies
- `OCR1.py` - Additional OCR implementation

## License

This project is open source and available under the MIT License.