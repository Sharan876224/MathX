"""
MathX — copy this .env to activate the venv and run commands.

IMPORTANT: All Python commands must be run from inside:
    mathx_project\

Quick commands (PowerShell from mathx_project\):
------------------------------------------------------

# Activate virtual environment
.\\venv\\Scripts\\Activate.ps1

# Start backend
uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000

# Run OCR training (demo pipeline test — no dataset needed)
python -m ai_training.ocr_training.train --epochs 2 --batch_size 2

# Run OCR training with real CROHME data
python -m ai_training.ocr_training.train `
    --crohme_images datasets\\crohme\\images `
    --crohme_labels datasets\\crohme\\formulas `
    --epochs 50 --batch_size 16

# Evaluate model
python -m ai_training.ocr_training.evaluate `
    --model_path saved_models\\ocr_best.pth `
    --tokenizer  saved_models\\tokenizer.json `
    --crohme_images datasets\\crohme\\images `
    --crohme_labels datasets\\crohme\\formulas

# Run Android app (from android_app\)
cd android_app; npx expo start

------------------------------------------------------
OR just double-click:  run.bat  for an interactive menu
"""
