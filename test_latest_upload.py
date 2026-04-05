
import sys
import os
import glob
from pathlib import Path
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

try:
    from backend.ocr.pipeline import run_ocr, _preprocess, _get_model
except ImportError as e:
    print(f"Import error: {e}")
    sys.exit(1)

def test_latest():
    # Find newest jpg in uploads/
    files = glob.glob("uploads/*.jpg")
    if not files:
        print("No uploads found.")
        return
    
    latest_file = max(files, key=os.path.getmtime)
    print(f"Testing latest image: {latest_file}")
    
    img = Image.open(latest_file)
    print(f"Original size: {img.size}, format: {img.format}, mode: {img.mode}")
    
    # Run the pipeline _preprocess
    proc_img = _preprocess(img)
    print(f"Preprocessed size: {proc_img.size}")
    
    model = _get_model()
    
    print("\n--- OCR Results ---")
    
    out_proc = model(proc_img)
    print(f"Result on preprocessed: {out_proc}")
    
    out_orig = model(img.convert("RGB"))
    print(f"Result on original: {out_orig}")
    
    # What if we scale it down but KEEP aspect ratio?
    # Full res images might be too big for ViT patches
    scaled = img.copy()
    scaled.thumbnail((800, 800), Image.Resampling.LANCZOS)
    print(f"Scaled size: {scaled.size}")
    out_scaled = model(scaled.convert("RGB"))
    print(f"Result on scaled: {out_scaled}")

    # What if we extract a crop from the center?
    w, h = img.size
    crop_size = min(w, h) // 2
    left = (w - crop_size) // 2
    top = (h - crop_size) // 2
    cropped = img.crop((left, top, left+crop_size, top+crop_size))
    print(f"Cropped size: {cropped.size}")
    out_crop = model(cropped.convert("RGB"))
    print(f"Result on cropped: {out_crop}")

if __name__ == "__main__":
    test_latest()
