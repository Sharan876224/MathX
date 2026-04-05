
import sys
import os
import glob
import numpy as np
from pathlib import Path
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

try:
    from backend.ocr.pipeline import _get_model
except ImportError as e:
    print(f"Import error: {e}")
    sys.exit(1)

def test_crop_logic():
    files = glob.glob("uploads/*.jpg")
    if not files:
        print("No uploads found.")
        return
    
    latest_file = max(files, key=os.path.getmtime)
    print(f"Testing latest image: {latest_file}")
    
    img = Image.open(latest_file)
    print(f"Original size: {img.size}")
    
    # Crop logic
    gray = img.convert("L")
    arr = np.array(gray)
    mask = arr < 180  # Dark text assumption
    
    rows = np.any(mask, axis=1)
    cols = np.any(mask, axis=0)
    
    if rows.any() and cols.any():
        ymin, ymax = np.where(rows)[0][[0, -1]]
        xmin, xmax = np.where(cols)[0][[0, -1]]
        
        pad = 80
        ymin = max(0, ymin - pad)
        ymax = min(arr.shape[0], ymax + pad)
        xmin = max(0, xmin - pad)
        xmax = min(arr.shape[1], xmax + pad)
        
        img_cropped = img.crop((xmin, ymin, xmax, ymax))
        print(f"Cropped size: {img_cropped.size}")
        
        # Test OCR on cropped
        model = _get_model()
        out = model(img_cropped)
        print(f"OCR Output (Cropped): {out}")
    else:
        print("No text found by simple threshold.")

if __name__ == "__main__":
    test_crop_logic()
