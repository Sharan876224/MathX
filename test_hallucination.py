
import sys
import io
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

try:
    from backend.ocr.pipeline import run_ocr, _preprocess, _get_model
except ImportError as e:
    print(f"Import error: {e}")
    sys.exit(1)

def test_hallucination():
    # Make a simple test image
    img = Image.new('RGB', (400, 100), color='white')
    d = ImageDraw.Draw(img)
    try:
        font = ImageFont.truetype("arial.ttf", 40)
    except:
        font = ImageFont.load_default()
    d.text((20, 20), "x + 2 = 0", fill=(0,0,0), font=font)
    
    # Save original
    img.save("test_original.png")
    
    # Run preprocess
    proc_img = _preprocess(img)
    proc_img.save("test_preprocessed.png")
    print(f"Original size: {img.size}")
    print(f"Preprocessed size: {proc_img.size}")
    
    # Run OCR via model directly
    model = _get_model()
    out = model(proc_img)
    print(f"OCR Output (Preprocessed): {out}")
    
    # Run OCR on original directly
    out_orig = model(img)
    print(f"OCR Output (Original): {out_orig}")
    
    # Run OCR on original with NO resizing, just L convert
    out_orig_l = model(img.convert("L").convert("RGB"))
    print(f"OCR Output (Original L): {out_orig_l}")

if __name__ == "__main__":
    test_hallucination()
