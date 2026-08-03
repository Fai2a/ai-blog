import os
from sqlalchemy.orm import Session
from app.db.models import Blog, Brand, KeywordCluster, ContentCalendar
from app.agents.sdk_pipeline import run_sdk_pipeline
from app.agents.cluster_agent import ClusterAgent
from app.agents.calendar_agent import CalendarAgent
from app.agents.traffic_agent import TrafficAgent


class AgentService:
    @staticmethod
    async def run_pipeline(input_text: str, brand_id: str, db: Session):
        """Run the blog generation pipeline using the OpenAI Agents SDK."""
        return await AgentService._run_sdk_pipeline(input_text, brand_id, db)

    # ─── SDK PIPELINE ─────────────────────────────────────────────────────────
    @staticmethod
    async def _run_sdk_pipeline(input_text: str, brand_id: str, db: Session):
        print("[SDK Pipeline] Starting OpenAI Agents SDK pipeline...")
        
        brand = db.query(Brand).filter(Brand.id == brand_id).first()
        personalization = {
            "goal": brand.goal if brand else "General ranking",
            "niche": brand.niche if brand else "General",
            "experience_level": brand.experience_level if brand else "Beginner"
        }
        
        result = await run_sdk_pipeline(input_text, personalization=personalization)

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

    # ─── STRATEGY PIPELINE (NEW) ──────────────────────────────────────────────
    @staticmethod
    async def run_strategy_pipeline(topic: str, brand_id: str, db: Session):
        """Run the strategic planning pipeline (Clusters + Calendar + Traffic)."""
        print(f"[Strategy Pipeline] Starting for topic: {topic}")
        
        # 1. Topic Clustering
        clusters = await ClusterAgent.run(topic)
        
        # 2. Content Calendar
        calendar = await CalendarAgent.run(clusters)
        
        # 3. Traffic Analysis
        traffic = await TrafficAgent.run(calendar)
        
        # Enrich calendar with traffic data
        for week in calendar:
            for post in week.get("posts", []):
                # Match by title or index
                for analysis in traffic:
                    if analysis.get("post_title") == post.get("title"):
                        post.update({
                            "difficulty": analysis.get("difficulty_score"),
                            "potential": analysis.get("traffic_potential"),
                            "ai_opportunity": analysis.get("ai_overview_opportunity")
                        })

        # Save Keyword Clusters
        cluster_record = KeywordCluster(
            brand_id=brand_id,
            root_topic=topic,
            clusters=clusters
        )
        db.add(cluster_record)
        
        # Save Content Calendar
        calendar_record = ContentCalendar(
            brand_id=brand_id,
            topic_input=topic,
            weeks=calendar
        )
        db.add(calendar_record)
        
        db.commit()
        db.refresh(cluster_record)
        db.refresh(calendar_record)
        
        print(f"[Strategy Pipeline] Strategy saved for brand: {brand_id}")
        
        return {
            "cluster_id": str(cluster_record.id),
            "calendar_id": str(calendar_record.id),
            "clusters": clusters,
            "calendar": calendar
        }
