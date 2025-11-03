"""Simple OCR CLI with a self-test.

Usage:
  python main.py --image PATH    # run OCR on an image
  python main.py --test          # run a small synthetic self-test

The script checks for required packages and for Tesseract availability
and prints helpful instructions if something is missing.
"""

import sys
import argparse

try:
	import cv2
	import pytesseract
	import numpy as np
	from PIL import Image, ImageDraw, ImageFont
except Exception as e:
	missing = str(e)
	print("One or more required packages are not installed:", missing)
	print("Install dependencies with: python -m pip install -r requirements.txt")
	raise


def ocr_image_from_path(image_path):
	img = cv2.imread(image_path)
	if img is None:
		raise FileNotFoundError(f"Unable to read image: {image_path}")
	gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
	th = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)[1]
	text = pytesseract.image_to_string(th)
	return text


def synthetic_test():
	# create a small image with text using PIL and run OCR on it
	w, h = 400, 120
	img = Image.new("RGB", (w, h), color=(255, 255, 255))
	draw = ImageDraw.Draw(img)
	try:
		font = ImageFont.load_default()
	except Exception:
		font = None
	test_text = "Hello 123"
	draw.text((10, 30), test_text, fill=(0, 0, 0), font=font)
	# convert to OpenCV format
	cv_img = cv2.cvtColor(np.array(img), cv2.COLOR_RGB2BGR)
	gray = cv2.cvtColor(cv_img, cv2.COLOR_BGR2GRAY)
	th = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)[1]
	text = pytesseract.image_to_string(th)
	return test_text, text


def check_tesseract_available():
	try:
		version = pytesseract.get_tesseract_version()
		return True, str(version)
	except Exception as e:
		return False, str(e)


def main():
	parser = argparse.ArgumentParser(description="Simple OCR CLI")
	parser.add_argument("--image", help="Path to image file to OCR")
	parser.add_argument("--test", action="store_true", help="Run a synthetic OCR self-test")
	args = parser.parse_args()

	ok, info = check_tesseract_available()
	if not ok:
		print("Tesseract does not appear to be available:", info)
		print("On Windows install it from: https://github.com/UB-Mannheim/tesseract/wiki")
		print("After installing, ensure the tesseract executable is on your PATH or set pytesseract.pytesseract.tesseract_cmd")
		# continue to allow user to see more helpful messages from attempted actions

	if args.test:
		expected, got = synthetic_test()
		print("Synthetic input:", expected)
		print("OCR output:", got.strip())
		if expected in got:
			print("Self-test succeeded")
		else:
			print("Self-test may have failed (OCR output didn't match exactly)")
		return

	if args.image:
		try:
			text = ocr_image_from_path(args.image)
			print("--- Extracted text ---")
			print(text)
		except FileNotFoundError as e:
			print(str(e))
			sys.exit(2)
		except Exception as e:
			print("Error during OCR:", e)
			sys.exit(1)
	else:
		parser.print_help()


if __name__ == "__main__":
	main()
import cv2
