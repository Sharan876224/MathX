
import sys
import os
import glob
import numpy as np
from pathlib import Path
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

try:
    from backend.ocr.pipeline import _get_reader
    from pix2tex.cli import LatexOCR
except ImportError as e:
    print(f"Import error: {e}")
    sys.exit(1)

def test_hybrid():
    # Load pix2tex model
    try:
        model = LatexOCR()
    except Exception as e:
        print(f"Failed to load pix2tex: {e}")
        return

    # Find newest jpg in uploads/
    files = glob.glob("uploads/*.jpg")
    if not files:
        print("No uploads found.")
        return
    
    latest_file = max(files, key=os.path.getmtime)
    print(f"Testing latest image: {latest_file}")
    
    img = Image.open(latest_file)
    print(f"Original size: {img.size}")
    
    # 1. Use EasyOCR to find the bounding box
    img_np = np.array(img.convert("RGB"))
    reader = _get_reader()
    detections = reader.readtext(img_np, detail=1)
    
    if not detections:
        print("EasyOCR found no text to crop.")
        return
    
    # Find min/max box
    min_x = min(min(pt[0] for pt in det[0]) for det in detections)
    max_x = max(max(pt[0] for pt in det[0]) for det in detections)
    min_y = min(min(pt[1] for pt in det[0]) for det in detections)
    max_y = max(max(pt[1] for pt in det[0]) for det in detections)
    
    # Add padding
    pad = max(int((max_y - min_y) * 0.2), 20) # 20% padding or at least 20px
    left = max(0, min_x - pad)
    top = max(0, min_y - pad)
    right = min(img.width, max_x + pad)
    bottom = min(img.height, max_y + pad)
    
    cropped_img = img.crop((left, top, right, bottom))
    print(f"Cropped to coordinates: left={left}, top={top}, right={right}, bottom={bottom}")
    print(f"Cropped size: {cropped_img.size}")
    
    # Save for debugging
    cropped_img.save("test_hybrid_crop.jpg")
    
    # 2. Pass to pix2tex
    try:
        latex_str = model(cropped_img)
        print(f"\n[Hybrid Pipeline Result] LaTeX: {latex_str}")
    except Exception as e:
        print(f"pix2tex error: {e}")

if __name__ == "__main__":
    test_hybrid()
