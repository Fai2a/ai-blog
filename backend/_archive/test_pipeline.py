import asyncio
from dotenv import load_dotenv
load_dotenv()

from app.agents.sdk_pipeline import run_sdk_pipeline

async def main():
    try:
        print("Running SDK pipeline for topic 'AI in Gardening'...")
        result = await run_sdk_pipeline("AI in Gardening")
        print("Success! Result keys:", result.keys())
        print("Title:", result["title"])
        print("Content length:", len(result["content"]))
    except Exception as e:
        print("Pipeline failed with exception:", e)

if __name__ == "__main__":
    asyncio.run(main())
