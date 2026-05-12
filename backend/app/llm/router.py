import json
import re
from app.llm.gemini_client import GeminiClient
from app.llm.groq_client import GroqClient


class LLMRouter:
    @staticmethod
    async def call(prompt: str, json_mode: bool = False):
        if json_mode:
            prompt += "\nReturn ONLY valid JSON. Ensure the output is a raw JSON string without any Markdown formatting or extra text."

        try:
            # Primary: Gemini
            response = GeminiClient.call(prompt)
            return response
        except Exception as e:
            print(f"Gemini failed: {e}. Falling back to Groq.")
            try:
                # Fallback: Groq
                response = GroqClient.call(prompt)
                return response
            except Exception as e2:
                print(f"Groq failed: {e2}")
                raise e2

    @staticmethod
    def _clean_and_parse(response: str) -> dict:
        """Attempt to clean and parse a JSON response from an LLM."""
        clean = response.strip()

        # Strip markdown code blocks
        if "```json" in clean:
            clean = clean.split("```json")[1].split("```")[0]
        elif "```" in clean:
            clean = clean.split("```")[1].split("```")[0]

        clean = clean.strip()

        # Find the outermost JSON object boundaries
        start_idx = clean.find("{")
        end_idx = clean.rfind("}")
        if start_idx == -1 or end_idx == -1:
            raise ValueError("No JSON object found in response")

        json_str = clean[start_idx:end_idx + 1]

        # Fix common LLM JSON errors:
        # 1. Trailing commas before } or ]
        json_str = re.sub(r",\s*([}\]])", r"\1", json_str)
        # 2. Bare strings in arrays/objects that are missing quotes
        # (Leave this to json.loads to catch naturally)

        return json.loads(json_str)

    @staticmethod
    async def call_json(prompt: str) -> dict:
        response = await LLMRouter.call(prompt, json_mode=True)
        try:
            return LLMRouter._clean_and_parse(response)
        except (json.JSONDecodeError, ValueError) as e:
            print(f"JSON Parse Error (attempt 1): {e}\nRaw Response: {response[:300]}...")

            # Retry with a stricter, more explicit prompt
            retry_prompt = (
                f"{prompt}\n\n"
                "CRITICAL: Your previous response contained invalid JSON.\n"
                "Rules:\n"
                "- Output ONLY a raw JSON object. No markdown, no code blocks, no prose.\n"
                "- All string values must be properly quoted.\n"
                "- Arrays must contain only strings or numbers, NOT nested objects unless explicitly required.\n"
                "- No trailing commas.\n"
                "- Do not add any text before or after the JSON object."
            )
            try:
                retry_response = await LLMRouter.call(retry_prompt, json_mode=False)
                return LLMRouter._clean_and_parse(retry_response)
            except Exception as e2:
                print(f"JSON Parse Error (attempt 2): {e2}\nRaw Response: {retry_response[:300]}...")
                raise e2
