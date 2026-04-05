@echo off
REM MathX Helper Scripts — run from mathx_project\ directory
REM Usage: scripts\run_backend.bat   OR   scripts\run_train.bat

echo.
echo ==========================================
echo  MathX — Run Menu
echo ==========================================
echo  1. Start Backend (uvicorn)
echo  2. Train OCR Model (demo mode)
echo  3. Train OCR Model (with CROHME dataset)
echo  4. Evaluate OCR Model
echo  5. Start Android App (Expo)
echo ==========================================
echo.
choice /C 12345 /M "Choose an option"

if errorlevel 5 goto expo
if errorlevel 4 goto evaluate
if errorlevel 3 goto train_full
if errorlevel 2 goto train_demo
if errorlevel 1 goto backend

:backend
echo.
echo Starting MathX Backend on http://localhost:8000 ...
venv\Scripts\uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
goto end

:train_demo
echo.
echo Training OCR model (demo — no dataset needed, pipeline smoke test)...
venv\Scripts\python -m ai_training.ocr_training.train --epochs 2 --batch_size 2 --save_dir saved_models
goto end

:train_full
echo.
echo Training OCR model on CROHME dataset (50 epochs)...
venv\Scripts\python -m ai_training.ocr_training.train ^
    --crohme_images datasets\crohme\images ^
    --crohme_labels datasets\crohme\formulas ^
    --epochs 50 --batch_size 16 --save_dir saved_models
goto end

:evaluate
echo.
echo Evaluating trained OCR model...
venv\Scripts\python -m ai_training.ocr_training.evaluate ^
    --model_path saved_models\ocr_best.pth ^
    --tokenizer  saved_models\tokenizer.json ^
    --crohme_images datasets\crohme\images ^
    --crohme_labels datasets\crohme\formulas
goto end

:expo
echo.
echo Starting Expo (React Native)...
cd android_app && npx expo start
goto end

:end
echo.
echo Done.
pause
