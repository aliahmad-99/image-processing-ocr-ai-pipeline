# Image Processing and OCR Pipeline

This project implements an **image processing pipeline** that enhances images, extracts text using OCR, and processes the extracted text using AI.

The goal is to improve text recognition from images with poor quality or distortions.

## Pipeline

The system performs the following steps:

1. **Image Preprocessing**
   - Grayscale conversion
   - Deblurring
   - Deskewing
   - Resolution enhancement
   - Image upscaling

2. **Text Extraction**
   - OCR using Tesseract

3. **Text Analysis**
   - Extracted text can be sent to an AI model for answering questions or analysis.

## Technologies

- Python
- OpenCV
- NumPy
- Pillow
- PyTorch
- Tesseract OCR

## Running the Project

Install dependencies:
pip install -r requirements.txt

Run the main script:
python main.py

## Applications

- Document digitization
- Automated document analysis
- Text extraction from scanned images
- Information retrieval from images