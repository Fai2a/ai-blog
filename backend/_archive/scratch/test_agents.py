import asyncio
from app.agents.writer_agent import WriterAgent
from app.agents.seo_agent import SEOAgent
from app.agents.aeo_agent import AEOAgent
from app.agents.geo_agent import GEOAgent
from app.agents.validator_agent import ValidatorAgent

async def test_imports():
    print("Testing agent imports and basic structure...")
    context = {
        "input": "test",
        "keywords": {},
        "seo": {"title": "Test Title", "meta_description": "Test Desc"},
        "aeo": {"faq": [], "paa": [], "featured_snippet": ""},
        "geo": {"geo_summary": "", "entity_graph": []},
        "scraped_data": {},
        "final_blog": "Test content"
    }
    print("All agents imported successfully.")
    return True

if __name__ == "__main__":
    asyncio.run(test_imports())
