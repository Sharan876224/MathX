
import sys
import io
import os
from pathlib import Path
from PIL import Image, ImageDraw

# Add project root to sys.path
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

try:
    from backend.ocr.pipeline import run_ocr
    print("Pipeline imported successfully")
except ImportError as e:
    print(f"Failed to import pipeline: {e}")
    sys.exit(1)

def test_ocr():
    # Create a simple test image with an equation
    img = Image.new('RGB', (400, 100), color='white')
    d = ImageDraw.Draw(img)
    # Using a simple font or default
    d.text((20, 20), "x^2 + 5x + 6 = 0", fill=(0,0,0))
    
    img_byte_arr = io.BytesIO()
    img.save(img_byte_arr, format='PNG')
    img_bytes = img_byte_arr.getvalue()
    
    print("Running OCR on test image...")
    result = run_ocr(img_bytes)
    print("OCR Result:", result)

if __name__ == "__main__":
    test_ocr()
