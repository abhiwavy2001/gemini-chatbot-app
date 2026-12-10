import os
import requests
from dotenv import load_dotenv

load_dotenv()
key = os.getenv("GEMINI_API_KEY")

models = [
    "gemini-3.1-flash-lite",
    "gemini-3.5-flash-lite",
    "gemini-3.5-flash",
    "gemini-flash-lite-latest",
    "gemini-flash-latest",
    "gemini-2.5-flash-lite",
]

headers = {"x-goog-api-key": key, "Content-Type": "application/json"}
body = {"contents": [{"parts": [{"text": "Say hi in one word."}]}]}

for model in models:
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
    try:
        response = requests.post(url, headers=headers, json=body, timeout=20)
        print(model, "->", response.status_code)
    except requests.exceptions.RequestException as e:
        print(model, "-> failed:", type(e).__name__)