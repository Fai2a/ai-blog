import os
import asyncio
from dotenv import load_dotenv
load_dotenv()

from openai import AsyncOpenAI
import agents
from agents import Agent, Runner

# Initialize the Gemini OpenAI-compatible client
client = AsyncOpenAI(
    api_key=os.getenv("GEMINI_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)
agents.set_default_openai_client(client)
agents.set_default_openai_api("chat_completions")

agent_b = Agent(
    name="Agent B",
    model="gemini-2.5-flash",
    instructions="You are Agent B. Say 'Agent B processed this: ' followed by the user input."
)

agent_a = Agent(
    name="Agent A",
    model="gemini-2.5-flash",
    instructions="You are Agent A. Always hand off to Agent B immediately.",
    handoffs=[agent_b]
)

async def main():
    try:
        print("Running pipeline...")
        result = await Runner.run(agent_a, "Hello World")
        print("Final output:", result.final_output)
    except Exception as e:
        print("Pipeline failed:", e)

if __name__ == "__main__":
    asyncio.run(main())
