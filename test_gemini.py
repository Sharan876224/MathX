import os
import glob
from pathlib import Path

# Fix relative imports
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))

from backend.ocr.pipeline import run_ocr

def test_gemini():
    # Find newest jpg in uploads/
    files = glob.glob("uploads/*.jpg")
    if not files:
        print("No uploads found.")
        return
    
    latest_file = max(files, key=os.path.getmtime)
    print(f"Testing latest image: {latest_file}")
    
    with open(latest_file, "rb") as f:
        image_bytes = f.read()
        
    result = run_ocr(image_bytes)
    print(f"\n[Gemini Pipeline Result]")
    print(result)

if __name__ == "__main__":
    test_gemini()
