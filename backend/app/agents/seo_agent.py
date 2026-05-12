from app.llm.router import LLMRouter

class SEOAgent:
    @staticmethod
    async def run(context: dict):
        prompt = f"""
        You are a world-class SEO content strategist.
        Your job is to create a technical SEO structure for a blog post.
        
        ─── INPUT ───
        Input: {context['input']}
        Raw Keywords: {context['keywords']}
        Scraped Data: {context['scraped_data']}
        
        ─── EXPERT RULES ───
        1. META TITLE: Max 60 characters. Must include Primary Keyword.
        2. META DESCRIPTION: Max 155 characters. Must include Primary Keyword and a CTA.
        3. KEYWORD CLUSTER (1-3-4): 1 Primary, 3 Secondary, 4 LSI.
        
        Generate a JSON object with these exact keys:
        - title: The Meta Title (string)
        - meta_description: The Meta Description (string)
        - keyword_plan: The 1-3-4 cluster data (object)
        - slug: Clean URL slug (string)
        
        Return ONLY valid JSON. No markdown blocks.
        """
        return await LLMRouter.call_json(prompt)
