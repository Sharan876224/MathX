
import sys
import io
import os
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

# Add project root to sys.path
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

try:
    from backend.ocr.pipeline import run_ocr, _get_model, _post_process
    print("Pipeline imported successfully")
except ImportError as e:
    print(f"Failed to import pipeline: {e}")
    sys.exit(1)

def test_variants():
    # Create a realistic test image with an equation
    img = Image.new('RGB', (600, 150), color='white')
    d = ImageDraw.Draw(img)
    # Try to make it look a bit more "realistic" with some noise or font
    try:
        # Try a common font if exists
        font = ImageFont.truetype("arial.ttf", 40)
    except:
        font = ImageFont.load_default()
        
    d.text((50, 40), "x^2 + 5x + 6 = 0", fill=(20, 20, 20), font=font)
    
    img_byte_arr = io.BytesIO()
    img.save(img_byte_arr, format='PNG')
    img_bytes = img_byte_arr.getvalue()
    
    model = _get_model()
    
    print("\n--- OCR Multi-Test ---\n")
    
    # 1. Current pipeline (with preprocess)
    print("Test 1: Current Pipeline (with preprocess)")
    res = run_ocr(img_bytes)
    print(f"Result: {res['plain_text']} (raw: {res['latex']})\n")
    
    # 2. No preprocess (Raw Image)
    print("Test 2: Raw Image (No preprocess)")
    try:
        raw_out = model(img)
        print(f"Result: {_post_process(raw_out)} (raw: {raw_out})\n")
    except Exception as e:
        print(f"Error in raw test: {e}\n")
        
    # 3. Minimal preprocess (Grayscale only)
    print("Test 3: Minimal Preprocess (Grayscale only)")
    try:
        gray = img.convert('L').convert('RGB')
        gray_out = model(gray)
        print(f"Result: {_post_process(gray_out)} (raw: {gray_out})\n")
    except Exception as e:
        print(f"Error in gray test: {e}\n")

if __name__ == "__main__":
    test_variants()
