import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.environ.get("GEMINI_API_KEY"))

try:
    for m in genai.list_models():
        if "vision" in m.name or "flash" in m.name or "pro" in m.name:
            print(m.name)
except Exception as e:
    print("Error:", e)
