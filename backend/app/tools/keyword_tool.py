from app.llm.router import LLMRouter

class KeywordTool:
    @staticmethod
    async def run(input_text: str, scraped_data: dict):
        prompt = f"""
        You are an SEO keyword strategist.
        Analyze the following input and generate a keyword strategy.
        Input: {input_text}
        Scraped Data (if any): {scraped_data}
        
        Generate:
        - primary_keyword
        - secondary_keywords (5-10)
        - long_tail_keywords (5-10)
        - search_intent (informational | transactional | navigational)
        
        Return JSON only.
        """
        return await LLMRouter.call_json(prompt)
