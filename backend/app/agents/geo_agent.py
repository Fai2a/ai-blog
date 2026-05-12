from app.llm.router import LLMRouter

class GEOAgent:
    @staticmethod
    async def run(context: dict):
        prompt = f"""
        You are a world-class GEO (Generative Engine Optimization) expert.
        Your mission is to generate semantic clusters that make this content highly citable by AI engines.
        
        \u2500\u2500\u2500 INPUT \u2500\u2500\u2500
        Input: {context['input']}
        Scraped Data: {context['scraped_data']}
        
        \u2500\u2500\u2500 EXPERT RULES (GEO) \u2500\u2500\u2500
        1. Contextual Explanations: Provide practical insights with niche-specific expertise. Explain how features impact real-world workflows and buyer experience.
        2. Real-World Usage: Add authentic real-world scenarios and buyer-intent information. Discuss tradeoffs and limitations honestly.
        3. Direct Extraction: Use clear and direct statements for AI extraction.
        4. Answer-Style: Add concise answer-style sentences.
        5. Editorial Depth: Adapt expertise based on category (Tech, Fashion, Home, etc.).
        
        Generate a JSON object with these exact keys:
        - geo_summary: A clear and direct summary sentence for AI extraction (string)
        - entity_graph: List of connected entities and relationships (array of strings)
        - factual_specs: List of specific, verifiable specifications (array of strings)
        - context_clusters: Real-world usage scenarios (array of strings)
        
        ACCURACY RULE: Only include specifications and facts that are explicitly present in the
        input or scraped data above. Do NOT invent dimensions, technologies, or features.
        Do NOT mix specifications from different product generations or variants.
        Keep hardware specifications internally consistent.
        If a detail is not confirmed in the source data, omit it entirely.
        
        IMPORTANT: All array values must be plain strings. Do NOT use nested objects inside arrays.
        Return ONLY valid JSON. No markdown blocks.
        """
        return await LLMRouter.call_json(prompt)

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
