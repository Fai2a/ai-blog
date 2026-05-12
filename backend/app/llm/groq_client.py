from groq import Groq
from app.core.config import settings

class GroqClient:
    @staticmethod
    def call(prompt: str):
        client = Groq(api_key=settings.GROQ_API_KEY)
        try:
            completion = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[
                    {"role": "user", "content": prompt}
                ]
            )
            return completion.choices[0].message.content
        except Exception as e:
            if "rate_limit_exceeded" in str(e) or "429" in str(e):
                print(f"Groq 70b rate limit exceeded. Falling back to llama-3.1-8b-instant...")
                completion = client.chat.completions.create(
                    model="llama-3.1-8b-instant",
                    messages=[
                        {"role": "user", "content": prompt}
                    ]
                )
                return completion.choices[0].message.content
            raise e
