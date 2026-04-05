"""
MathX — Synthetic Dataset Generator
Generates training-ready equation images + LaTeX labels without any downloads.

Uses PIL to render printed math expressions as grayscale images.
Creates ~3,000 samples covering: linear, quadratic, fractions, integrals,
derivatives, trigonometric, and logarithmic equations.

Usage:
    python generate_synthetic_dataset.py

Output:
    datasets/synthetic/images/  — PNG images
    datasets/synthetic/formulas/ — matching .txt LaTeX labels
Then train the OCR model:
    python -m ai_training.ocr_training.train \
        --crohme_images datasets/synthetic/images \
        --crohme_labels datasets/synthetic/formulas \
        --epochs 30 --batch_size 8 --save_dir saved_models
"""

import random
import string
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np

OUT_IMAGES  = Path("datasets/synthetic/images")
OUT_LABELS  = Path("datasets/synthetic/formulas")
OUT_IMAGES.mkdir(parents=True, exist_ok=True)
OUT_LABELS.mkdir(parents=True, exist_ok=True)

# ── Formula generators ─────────────────────────────────────────────────────────

def rnd_int(lo=-12, hi=12, nonzero=False):
    v = random.randint(lo, hi)
    if nonzero and v == 0:
        v = 1
    return v

def coeff(c, var="x", first=False):
    if c == 0:  return ""
    if c == 1:  return var if not first else var
    if c == -1: return f"-{var}"
    return f"{c}{var}" if first else f"{c:+}{var}"

VARS = ["x", "y", "t", "n", "k"]
CONSTS = list(range(-10, 11))

def gen_linear():
    a = rnd_int(1, 9, nonzero=True)
    b = rnd_int(-9, 9)
    c = rnd_int(-20, 20)
    v = random.choice(VARS)
    lhs = f"{a}{v} + {b}" if b >= 0 else f"{a}{v} - {abs(b)}"
    return f"{lhs} = {c}", f"{lhs} = {c}"

def gen_quadratic():
    a = rnd_int(1, 5, nonzero=True)
    b = rnd_int(-6, 6)
    c = rnd_int(-9, 9)
    v = random.choice(VARS)
    bs = f"+ {b}" if b >= 0 else f"- {abs(b)}"
    cs = f"+ {c}" if c >= 0 else f"- {abs(c)}"
    lhs = f"{a}{v}^2 {bs}{v} {cs}"
    return f"{lhs} = 0", f"{lhs} = 0"

def gen_fraction_eq():
    a = rnd_int(1, 9, nonzero=True)
    b = rnd_int(1, 9, nonzero=True)
    c = rnd_int(-9, 9)
    v = random.choice(VARS)
    return rf"\frac{{{a}}}{{{b}}} {v} = {c}", rf"\frac{{{a}}}{{{b}}} {v} = {c}"

def gen_fraction_arith():
    a, b = rnd_int(1, 8, True), rnd_int(1, 8, True)
    c, d = rnd_int(1, 8, True), rnd_int(1, 8, True)
    result_n = a * d + b * c
    result_d = b * d
    return (rf"\frac{{{a}}}{{{b}}} + \frac{{{c}}}{{{d}}} = \frac{{{result_n}}}{{{result_d}}}",
            rf"\frac{{{a}}}{{{b}}} + \frac{{{c}}}{{{d}}} = \frac{{{result_n}}}{{{result_d}}}")

def gen_integral():
    funcs = [
        (r"\int x \, dx", r"\int x \, dx"),
        (r"\int x^2 \, dx", r"\int x^2 \, dx"),
        (r"\int e^x \, dx", r"\int e^x \, dx"),
        (r"\int \sin(x) \, dx", r"\int \sin(x) \, dx"),
        (r"\int \cos(x) \, dx", r"\int \cos(x) \, dx"),
    ]
    a, b = sorted(random.sample(range(0, 5), 2))
    f, l = random.choice(funcs)
    if random.random() > 0.5:
        return f, l
    return (f.replace(r"\int", rf"\int_{{{a}}}^{{{b}}}"),
            l.replace(r"\int", rf"\int_{{{a}}}^{{{b}}}"))

def gen_derivative():
    funcs = [
        r"\frac{d}{dx} x^2",
        r"\frac{d}{dx} x^3",
        r"\frac{d}{dx} e^x",
        r"\frac{d}{dx} \sin(x)",
        r"\frac{d}{dx} \cos(x)",
        r"\frac{d}{dx} \ln(x)",
        r"\frac{d}{dx} x^n",
    ]
    f = random.choice(funcs)
    return f, f

def gen_trig():
    tpls = [
        r"\sin^2(x) + \cos^2(x) = 1",
        r"\tan(x) = \frac{\sin(x)}{\cos(x)}",
        r"\sin(2x) = 2\sin(x)\cos(x)",
        r"\cos(2x) = \cos^2(x) - \sin^2(x)",
        r"\sec^2(x) = 1 + \tan^2(x)",
    ]
    return random.choice(tpls), random.choice(tpls)

def gen_log():
    b = random.choice([2, 10])
    a = random.randint(2, 100)
    tpls = [
        rf"\log_{{{b}}}({a})",
        rf"\ln(x) + \ln(y) = \ln(xy)",
        rf"\log(x^2) = 2\log(x)",
        rf"e^{{\ln(x)}} = x",
    ]
    t = random.choice(tpls)
    return t, t

def gen_sqrt():
    n = random.choice([2, 3, 4, 5, 9, 16, 25])
    v = random.choice(VARS)
    tpls = [
        rf"\sqrt{{{n}}}",
        rf"\sqrt{{{v}^2 + 1}}",
        rf"\sqrt{{b^2 - 4ac}}",
        rf"\sqrt[3]{{{n}}}",
    ]
    t = random.choice(tpls)
    return t, t

def gen_sum():
    n = random.choice(["n", "10", "\\infty"])
    tpls = [
        rf"\sum_{{i=1}}^{{{n}}} i = \frac{{n(n+1)}}{{2}}",
        rf"\sum_{{i=0}}^{{{n}}} x^i",
        rf"\sum_{{n=1}}^{{\infty}} \frac{{1}}{{n^2}} = \frac{{\pi^2}}{{6}}",
    ]
    t = random.choice(tpls)
    return t, t

def gen_system():
    a1, b1, c1 = rnd_int(1, 5, True), rnd_int(1, 5), rnd_int(-10, 10)
    a2, b2, c2 = rnd_int(1, 5), rnd_int(1, 5, True), rnd_int(-10, 10)
    f = (f"{a1}x + {b1}y = {c1}, "
         f"{a2}x + {b2}y = {c2}")
    return f, f

def gen_polynomial():
    degree = random.choice([3, 4])
    coeffs = [rnd_int(-4, 4, True)] + [rnd_int(-4, 4) for _ in range(degree)]
    v = "x"
    terms = []
    for i, c in enumerate(coeffs):
        exp = degree - i
        if c == 0: continue
        if exp == 0:
            terms.append(f"{c:+}")
        elif exp == 1:
            terms.append(f"{c:+}{v}")
        else:
            terms.append(f"{c:+}{v}^{{{exp}}}")
    expr = "".join(terms).lstrip("+")
    return f"{expr} = 0", f"{expr} = 0"

GENERATORS = [
    (gen_linear,       10),
    (gen_quadratic,     8),
    (gen_fraction_eq,   6),
    (gen_fraction_arith,5),
    (gen_integral,      6),
    (gen_derivative,    5),
    (gen_trig,          4),
    (gen_log,           4),
    (gen_sqrt,          4),
    (gen_sum,           3),
    (gen_system,        3),
    (gen_polynomial,    3),
]

# ── Image renderer ─────────────────────────────────────────────────────────────

IMG_W, IMG_H = 512, 64
BG_RANGE = (240, 255)
FONT_SIZES = [16, 18, 20, 22]

def get_font(size):
    """Try to load a monospace font, fall back to default."""
    try:
        # Try common system fonts
        for name in ["cour.ttf", "DejaVuSansMono.ttf", "LiberationMono-Regular.ttf",
                     "consola.ttf", "Consolas.ttf"]:
            try:
                return ImageFont.truetype(name, size)
            except Exception:
                pass
        return ImageFont.load_default()
    except Exception:
        return ImageFont.load_default()

def render_formula(latex_text: str) -> Image.Image:
    bg = random.randint(*BG_RANGE)
    img = Image.new("L", (IMG_W, IMG_H), color=bg)
    draw = ImageDraw.Draw(img)
    sz = random.choice(FONT_SIZES)
    font = get_font(sz)
    # Jitter text position
    x = random.randint(4, 20)
    y = random.randint(6, max(7, IMG_H // 2 - sz))
    # Random ink colour (dark)
    ink = random.randint(0, 40)
    draw.text((x, y), latex_text, fill=ink, font=font)
    # Light noise
    arr = np.array(img, dtype=np.float32)
    noise = np.random.normal(0, random.uniform(1, 4), arr.shape)
    arr = np.clip(arr + noise, 0, 255).astype(np.uint8)
    img = Image.fromarray(arr)
    # Occasional slight blur
    if random.random() < 0.3:
        img = img.filter(ImageFilter.GaussianBlur(radius=0.5))
    return img

# ── Main generation loop ───────────────────────────────────────────────────────

def main():
    # Build weighted generator list
    pool = []
    for gen, weight in GENERATORS:
        pool.extend([gen] * weight)

    TARGET = 3000
    print(f"🏗️  Generating {TARGET} synthetic equation samples...")

    count = 0
    seen  = set()
    attempts = 0

    while count < TARGET and attempts < TARGET * 10:
        attempts += 1
        gen = random.choice(pool)
        try:
            text, label = gen()
        except Exception:
            continue

        if label in seen or len(label) < 3 or len(label) > 120:
            continue
        seen.add(label)

        stem = f"syn_{count:05d}"
        img = render_formula(text)
        img.save(str(OUT_IMAGES / f"{stem}.png"))
        (OUT_LABELS / f"{stem}.txt").write_text(label, encoding="utf-8")
        count += 1

        if count % 500 == 0:
            print(f"   {count}/{TARGET} generated...")

    print(f"\n✅ Done! {count} samples saved.")
    print(f"   Images  → {OUT_IMAGES.resolve()}")
    print(f"   Labels  → {OUT_LABELS.resolve()}")
    print()
    print("▶️  Now train the model:")
    print("   python -m ai_training.ocr_training.train \\")
    print("       --crohme_images datasets/synthetic/images \\")
    print("       --crohme_labels datasets/synthetic/formulas \\")
    print("       --epochs 30 --batch_size 8 --save_dir saved_models")

if __name__ == "__main__":
    main()
