import os
from sqlalchemy.orm import Session
from app.db.models import Blog
from app.agents.sdk_pipeline import run_sdk_pipeline

# Legacy imports for fallback
from app.agents.orchestrator import OrchestratorAgent
from app.agents.seo_agent import SEOAgent
from app.agents.aeo_agent import AEOAgent
from app.agents.geo_agent import GEOAgent
from app.agents.writer_agent import WriterAgent
from app.agents.validator_agent import ValidatorAgent
from app.tools.url_scraper import URLScraper
from app.tools.keyword_tool import KeywordTool




class AgentService:
    @staticmethod
    async def run_pipeline(input_text: str, brand_id: str, db: Session):
        """Run the blog generation pipeline using OpenAI Agents SDK."""
        _USE_SDK = True
        if _USE_SDK:
            try:
                return await AgentService._run_sdk_pipeline(input_text, brand_id, db)
            except Exception as e:
                print(f"[SDK Pipeline] Failed: {e}. Falling back to legacy pipeline.")

        return await AgentService._run_legacy_pipeline(input_text, brand_id, db)

    # ─── SDK PIPELINE ─────────────────────────────────────────────────────────
    @staticmethod
    async def _run_sdk_pipeline(input_text: str, brand_id: str, db: Session):
        print("[SDK Pipeline] Starting OpenAI Agents SDK pipeline...")
        result = await run_sdk_pipeline(input_text)

        blog = Blog(
            brand_id=brand_id,
            title=result["title"],
            content=result["content"],
            meta_description=result["meta_description"],
            image_url=result.get("image_url", ""),
            keyword_targets=result.get("keyword_targets", {}),
            source_url=input_text if input_text.startswith("http") else None,
        )
        db.add(blog)
        db.commit()
        db.refresh(blog)

        print(f"[SDK Pipeline] Blog saved: {blog.id}")
        return {
            "blog_id": str(blog.id),
            "title": blog.title,
            "content": blog.content,
            "image_url": blog.image_url,
            "meta_description": blog.meta_description,
        }

    # ─── LEGACY PIPELINE (Gemini/Groq fallback) ───────────────────────────────
    @staticmethod
    async def _run_legacy_pipeline(input_text: str, brand_id: str, db: Session):
        print("[Legacy Pipeline] Starting Gemini/Groq pipeline...")

        orchestration = await OrchestratorAgent.run(input_text)

        context = {
            "input": input_text,
            "is_url": orchestration["is_url"],
            "scraped_data": {},
            "keywords": {},
            "seo": {},
            "aeo": {},
            "geo": {},
            "draft_blog": "",
            "final_blog": "",
        }

        if context["is_url"]:
            context["scraped_data"] = await URLScraper.scrape(input_text)

        context["keywords"] = await KeywordTool.run(input_text, context["scraped_data"])
        context["seo"] = await SEOAgent.run(context)
        context["aeo"] = await AEOAgent.run(context)
        context["geo"] = await GEOAgent.run(context)

        final_blog_content = await WriterAgent.run(context)
        context["final_blog"] = final_blog_content

        await ValidatorAgent.run(context)

        blog = Blog(
            brand_id=brand_id,
            title=context["seo"]["title"],
            content=context["final_blog"],
            meta_description=context["seo"]["meta_description"],
            image_url=context["scraped_data"].get("image", ""),
            keyword_targets=context["keywords"],
            source_url=input_text if context["is_url"] else None,
        )
        db.add(blog)
        db.commit()
        db.refresh(blog)

        print(f"[Legacy Pipeline] Blog saved: {blog.id}")
        return {
            "blog_id": str(blog.id),
            "title": blog.title,
            "content": blog.content,
            "image_url": blog.image_url,
            "meta_description": blog.meta_description,
        }
