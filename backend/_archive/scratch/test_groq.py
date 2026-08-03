import os
from dotenv import load_dotenv
load_dotenv()

from groq import Groq

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

try:
    print("Listing Groq models...")
    models = client.models.list()
    for m in models.data:
        print(f"- ID: {m.id}")
except Exception as e:
    print("Failed to list models:", e)
