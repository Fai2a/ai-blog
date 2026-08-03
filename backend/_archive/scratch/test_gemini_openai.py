import os
from dotenv import load_dotenv
load_dotenv()

from openai import OpenAI

client = OpenAI(
    api_key=os.getenv("GEMINI_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

try:
    print("Testing Gemini via OpenAI compatibility layer...")
    resp = client.chat.completions.create(
        model="gemini-2.5-flash",
        messages=[{"role": "user", "content": "Say hello in one word."}]
    )
    print("Response:", resp.choices[0].message.content)
except Exception as e:
    print("Failed:", e)
