from app.llm.router import LLMRouter

class AEOAgent:
    @staticmethod
    async def run(context: dict):
        prompt = f"""
        You are a world-class AEO (Answer Engine Optimization) expert.
        Your job is to optimize content for voice search, featured snippets, and AI answers.
        
        ─── INPUT ───
        Input: {context['input']}
        Keywords: {context['keywords']}
        
        ─── EXPERT RULES ───
        1. FAQs: Generate ONLY 3-5 FAQs. Focus exclusively on HIGH-INTENT questions —
           the questions real buyers/users ask right before making a decision.
           Avoid generic or obvious questions. Each answer must be concise (max 40 words), direct, and informative.
        2. PAA: 3 "People Also Ask" style questions only. Max 30 words per answer.
        3. SNIPPET: A 40-60 word definition optimized for featured snippets.
        
        ─── ACCURACY RULES ───
        * Do NOT invent specifications, features, or product details.
        * Only answer based on facts provided in the input or known for the primary keyword.
        * If a detail is unavailable, do not guess or fabricate it.
        
        Generate a JSON object with these exact keys:
        - faq: List of 3-5 objects with "question" and "answer" keys (array)
        - paa: List of 3 objects with "question" and "answer" keys (array)
        - featured_snippet: 40-60 word definition paragraph (string)
        
        Return ONLY valid JSON. No markdown blocks.
        """
        return await LLMRouter.call_json(prompt)
