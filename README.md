# MathX

MathX is an AI-powered math solving application built with a React Native Expo frontend and a Python FastAPI backend. It allows users to scan or upload handwritten or printed math equations, processes them using custom OCR, and provides step-by-step solutions using a comprehensive math solver backend.

## 🚀 Features

- **Scan Equations**: Use the device camera to scan handwritten or printed math equations.
- **Upload Images**: Upload images of math equations from the gallery.
- **Robust OCR**: Advanced OCR capabilities using custom models to convert images into readable text (LaTeX).
- **Step-by-Step Solutions**: Solves equations using SymPy and provides detailed, step-by-step mathematical solutions.
- **User Authentication**: Secure JWT-based authentication for user login and registration.
- **History Tracking**: Saves previously solved equations for quick reference and tracking.

## 🛠️ Technology Stack

### Frontend (`/android_app`)
- **Framework**: [React Native](https://reactnative.dev/) & [Expo](https://expo.dev/)
- **Navigation**: React Navigation (Bottom Tabs, Stack)
- **State Management**: Zustand
- **Camera & File System**: Expo Camera, Image Picker, File System
- **Styling**: Native StyleSheet & Expo Linear Gradient

### Backend (`/backend`)
- **API Framework**: [FastAPI](https://fastapi.tiangolo.com/)
- **Database**: SQLite (managed with SQLAlchemy)
- **Math Solver**: SymPy
- **OCR/ML**: PyTorch, OpenCV, torchvision, Pillow
- **Authentication**: JWT, passlib, bcrypt

## 📁 Project Structure

```text
mathx_project/
├── android_app/        # React Native (Expo) frontend application
├── backend/            # FastAPI python backend
├── ai_training/        # Scripts for AI model training
├── datasets/           # Datasets for model training
├── saved_models/       # Saved OCR AI models
└── mathx.db            # SQLite Database
```

## ⚙️ Getting Started

### Prerequisites

- [Node.js](https://nodejs.org/) (v16 or higher recommended)
- [Python 3.8+](https://www.python.org/)
- [Expo CLI](https://docs.expo.dev/get-started/installation/)

### 1. Setup the Backend

Navigate to the project root directory, then into the backend directory, set up a virtual environment, and install dependencies:

```bash
cd backend
python -m venv venv

# Activate the virtual environment:
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies:
pip install -r requirements.txt

# Create .env file based on the example:
copy .env.example .env
```

Start the backend server:

```bash
uvicorn main:app --reload
# Alternatively, you can use the run.bat script in the root directory if on Windows.
```
The API will run on `http://127.0.0.1:8000`.

### 2. Setup the Frontend (Expo App)

Open a new terminal window, navigate to the `android_app` directory, and install dependencies:

```bash
cd android_app
npm install
```

Start the Expo development server:

```bash
npm start
```

Use the Expo Go app on your iOS or Android device to scan the QR code to run the app on a physical device, or press `a` or `i` to launch it on an emulator.

## ✨ License

This project is licensed under the MIT License.
