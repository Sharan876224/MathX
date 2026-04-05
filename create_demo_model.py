"""
MathX — Create Demo OCR Model
Generates ocr_best.pth + tokenizer.json so the full app pipeline works
while you prepare the real training dataset.

The model has correct architecture but random weights — it will output
something for every image (not accurate until trained on CROHME).

Usage:
    python create_demo_model.py

After this, the backend /solve endpoint will work end-to-end.
Train the real model later with:
    python -m ai_training.ocr_training.train --crohme_images ...
"""

import sys
import torch
from pathlib import Path

# Ensure project root is on path
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from ai_training.ocr_training.model import MathXOCR
from ai_training.ocr_training.tokenizer import LaTeXTokenizer

SAVE_DIR = ROOT / "saved_models"
SAVE_DIR.mkdir(parents=True, exist_ok=True)

# ── Build demo tokenizer 
DEMO_FORMULAS = [
    r"x^2 + 2x + 1 = 0",
    r"x^2 - 5x + 6 = 0",
    r"\frac{a}{b} + c = d",
    r"\int x^2 \, dx",
    r"\sqrt{b^2 - 4ac}",
    r"\log(x) + \sin(x) = 0",
    r"\frac{d}{dx} e^x = e^x",
    r"2x + 3 = 7",
    r"x + y = 10",
    r"\frac{1}{2} + \frac{1}{3} = \frac{5}{6}",
    r"a^2 + b^2 = c^2",
    r"\int_0^1 x \, dx = \frac{1}{2}",
    r"\lim_{x \to 0} \frac{\sin x}{x} = 1",
    r"x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}",
    r"\sum_{i=1}^{n} i = \frac{n(n+1)}{2}",
]

print("🔤 Building demo tokenizer...")
tok = LaTeXTokenizer()
tok.build(DEMO_FORMULAS, min_freq=1)
tok_path = str(SAVE_DIR / "tokenizer.json")
tok.save(tok_path)
print(f"   Vocab size: {tok.vocab_size} tokens")

# ── Create model with correct architecture ─────────────────────────────────────
print("🧠 Initialising MathXOCR model architecture...")
model = MathXOCR(
    vocab_size=tok.vocab_size,
    cnn_channels=512,
    lstm_hidden=256,
    embed_dim=256,
    decoder_dim=512,
    max_len=150,
)

total_params = sum(p.numel() for p in model.parameters())
print(f"   Parameters: {total_params:,}")

# ── Save model state dict as ocr_best.pth ─────────────────────────────────────
model_path = SAVE_DIR / "ocr_best.pth"
torch.save(model.state_dict(), str(model_path))

print(f"\n Demo model saved → {model_path}")
print(f" Tokenizer saved  → {tok_path}")
print()
print("  This is a demo model with RANDOM WEIGHTS.")
print("   The /solve endpoint will now work end-to-end.")
print("   For real equation recognition, train on CROHME:")
print()
print("   python -m ai_training.ocr_training.train \\")
print("       --crohme_images datasets\\crohme\\images \\")
print("       --crohme_labels datasets\\crohme\\formulas \\")
print("       --epochs 50 --batch_size 16")
