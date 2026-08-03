import os
from dotenv import load_dotenv
load_dotenv()

from google import genai

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

models = [
    "gemini-2.5-flash",
    "gemini-2.0-flash",
    "gemini-1.5-flash",
    "gemini-1.5-pro",
]

for m in models:
    try:
        print(f"Testing model {m}...")
        response = client.models.generate_content(
            model=m,
            contents="Say 'OK'",
        )
        print(f"-> SUCCESS ({m}):", response.text.strip())
    except Exception as e:
        print(f"-> FAILED ({m}):", e)
