import os
from dotenv import load_dotenv
load_dotenv()

try:
    import litellm
    print("litellm imported successfully!")
    print("Testing litellm with gemini/gemini-2.5-flash...")
    resp = litellm.completion(
        model="gemini/gemini-2.5-flash",
        messages=[{"role": "user", "content": "Say hello"}]
    )
    print("litellm response:", resp.choices[0].message.content)
except Exception as e:
    print("litellm failed with:", e)
