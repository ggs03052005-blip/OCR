import cv2
import pytesseract
import numpy as np
from PIL import Image

def ocr_image(image_path):
    """
    Perform OCR on the given image.
    
    Args:
        image_path (str): Path to the image file
         
    Returns:
        str: Extracted text from the image
    """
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
    image_path = "path_to_your_image.jpg"  # Replace with your image path
    try:
        extracted_text = ocr_image(image_path)
        print("Extracted Text:")
        print(extracted_text)
    except Exception as e:
        print(f"An error occurred: {str(e)}")

if __name__ == "__main__":
    main()