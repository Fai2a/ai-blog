from app.llm.router import LLMRouter
import re

class OrchestratorAgent:
    @staticmethod
    async def run(input_text: str):
        # Basic regex check for URL, but we also ask the LLM to be sure
        is_url_pattern = re.match(r'^https?://[^\s/$.?#].[^\s]*$', input_text)
        
        prompt = f"""
        You are an orchestrator agent for an AI Blog Generator.
        Your job is to detect whether the user input is a URL or a topic.
        
        Input: {input_text}
        
        Return structured JSON only:
        {{
          "is_url": true/false,
          "next_step": "scraper | keyword"
        }}
        """
        result = await LLMRouter.call_json(prompt)
        
        # Override if regex is strong but LLM is unsure
        if is_url_pattern:
            result["is_url"] = True
            result["next_step"] = "scraper"
            
        return result
        
