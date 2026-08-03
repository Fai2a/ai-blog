import os
from dotenv import load_dotenv
load_dotenv()

import httpx

api_key = os.getenv("GROQ_API_KEY")
headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json"
}
payload = {
    "model": "llama-3.1-8b-instant",
    "messages": [{"role": "user", "content": "Say hello"}],
    "max_tokens": 10
}

resp = httpx.post("https://api.groq.com/openai/v1/chat/completions", json=payload, headers=headers)
print("Status Code:", resp.status_code)
for k, v in resp.headers.items():
    if "ratelimit" in k:
        print(f"{k}: {v}")
