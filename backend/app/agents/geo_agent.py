from app.llm.router import LLMRouter

class GEOAgent:
    @staticmethod
    async def audit(content: str):
        prompt = f"""
        You are a TOUGH, critical AI Retrieval Auditor specializing in GEO (Generative Engine Optimization).
        Your mission is to perform a granular, high-stakes audit of the following content.
        
        CRITICAL: DO NOT give generic or high scores (e.g., 80+) unless the content is truly exceptional. 
        Most AI-generated content should score between 55-75.
        
        Blog Content: {content[:5000]}
        
        GRADING RUBRIC:
        - 0-40: Generic AI filler, vague advice, no factual specs, low citation value.
        - 41-60: Standard blog content, some structure, but lacks expert "insider" depth.
        - 61-80: Strong content with specific use cases, good heading hierarchy, and clear answers.
        - 81-100: Exceptional authority, unique insights, perfect entity linking, and high RAG compatibility.
        
        Analyze the blog content and generate a unique JSON report:
        - geo_score: A PRECISE number (e.g., 67, 74, 58) based on semantic density.
        - metrics: A dictionary with 9 keys (each with "score" [0-10] and "feedback"). 
          FEEDBACK RULE: Be critical. Point out EXACTLY what is missing or generic.
            - faq_coverage: Are the questions specific or generic?
            - user_intent: Does it map to transactional or just informational?
            - styling_recs: Are they actionable or obvious?
            - occasion_context: Is the context grounded in real life?
            - expert_depth: Is there actual "industry-only" knowledge?
            - comparative_weight: Are the comparisons fair and detailed?
            - rag_compatibility: Is the text chunk-friendly for vector retrieval?
            - contextual_grounding: Is it anchored in facts or fluff?
            - entity_linking: Are key concepts clearly defined?
        - roadmap: 5 high-impact, TOUGH improvement instructions.
        - weight_summary: A critical summary (25 words) of why the score isn't higher.
        
        Return ONLY valid JSON. No prose.
        """
        return await LLMRouter.call_json(prompt)
