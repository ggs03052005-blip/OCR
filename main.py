import cv2
import pytesseract
import numpy as np
from PIL import Image

def ocr_image(image_path):
    # Read the image
    image = cv2.imread(image_path)
    
    # Convert to grayscale
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    
    # Apply thresholding to preprocess the image
    threshold = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)[1]
    
    # Perform OCR on the image
    text = pytesseract.image_to_string(threshold)
    
    return text

def main():
    # Example usage
    image_path = "D:\Multi\OCR\image.png"  # Replace with your image path
    try:
        extracted_text = ocr_image(image_path)
        print("Extracted Text:")
        print(extracted_text)
    except Exception as e:
        print(f"An error occurred: {str(e)}")

if __name__ == "__main__":
    main()