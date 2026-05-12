from app.llm.router import LLMRouter

class ValidatorAgent:
    @staticmethod
    async def run(context: dict):
        prompt = f"""
        You are a world-class content auditor. Your job is to strictly validate the blog content.
        
        Blog Content: {context['final_blog']}
        
        STRICT EDITORIAL CHECKLIST (FAIL IF ANY RULE IS BROKEN):
        1.  PROFESSIONAL TONE: Does the article sound like a niche editor (PASS) or a generic AI copywriter (FAIL)?
        2.  NO FLUFF: Does it avoid generic AI filler, robotic intros, and overused superlatives (perfect, ideal, amazing)?
        3.  ACCURACY: Does it avoid ALL hallucinations? (No invented specs, pricing, or compatibility).
        4.  CONSISTENCY: Are technical specs internally consistent? (No generation/variant mixing).
        5.  GEO DEPTH: Does it explain real-world impact, tradeoffs, and limitations honestly?
        6.  CATEGORY AWARENESS: Is the style adapted to the specific category (Tech, Fashion, Home, etc.)?
        7.  STRUCTURE: Are sections properly connected? (No placeholders, "Image:" labels, or metadata).
        8.  AEO/SEO: Is there an H1-H3 structure and a 3-5 item high-intent FAQ?
        9.  READABILITY: Is there natural sentence variation and human-like flow?
        10. WORD COUNT: Is the content between 800-900 words?

        Return JSON only:
        {{
          "status": "PASS | FAIL",
          "failed_rules": [],
          "fix_instructions": "..."
        }}
        """
        return await LLMRouter.call_json(prompt)
