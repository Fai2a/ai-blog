import os
from dotenv import load_dotenv
load_dotenv()

try:
    from any_llm import AnyLLM
    print("any_llm imported successfully!")
    client = AnyLLM()
    # Let's test a chat completion via any_llm
    # To run Gemini, any_llm needs GEMINI_API_KEY. It is set in .env.
    print("Testing any_llm with gemini/gemini-2.5-flash...")
    resp = client.chat.completions.create(
        model="gemini/gemini-2.5-flash",
        messages=[{"role": "user", "content": "Say hello"}]
    )
    print("any_llm response:", resp.choices[0].message.content)
except Exception as e:
    print("any_llm failed with:", e)
