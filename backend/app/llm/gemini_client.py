from google import genai
from app.core.config import settings


class GeminiClient:
    # Try models in order until one works
    _MODELS = ["gemini-2.0-flash", "gemini-1.5-flash", "gemini-1.5-flash-latest"]

    @staticmethod
    def call(prompt: str) -> str:
        client = genai.Client(api_key=settings.GEMINI_API_KEY)
        last_error = None

        for model in GeminiClient._MODELS:
            try:
                response = client.models.generate_content(
                    model=model,
                    contents=prompt,
                )
                return response.text
            except Exception as e:
                error_str = str(e)
                # Only continue to next model on quota/not-found errors
                if any(code in error_str for code in ["429", "404", "not found", "RESOURCE_EXHAUSTED", "quota"]):
                    print(f"[Gemini] {model} unavailable: {error_str[:80]}. Trying next model...")
                    last_error = e
                    continue
                # For any other error (auth, network, etc.) raise immediately
                raise e

        raise last_error
