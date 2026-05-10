import cv2
import numpy as np

def check_quality(image_path):
    # 1. Load image and convert to grayscale
    img = cv2.imread(image_path)
    if img is None:
        return "Error: Image not found"
        
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # 2. Edge Detection & Thresholding
    ret, thresh = cv2.threshold(gray, 127, 255, 0)
    contours, _ = cv2.findContours(thresh, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

    # 3. Look for a rectangular shape (The Price Tag)
    has_tag = False
    for cnt in contours:
        # Approximate the shape
        approx = cv2.approxPolyDP(cnt, 0.01 * cv2.arcLength(cnt, True), True)
        
        # A rectangle has 4 corners
        if len(approx) == 4: 
            has_tag = True
            break

    return "Pass: Tag Detected" if has_tag else "Fail: No Tag Found"

# To test it, you can call it with an image path
# print(check_quality('test_image.jpg'))