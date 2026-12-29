
import asyncio
from agent_framework import Agent
from agent_framework.openai import OpenAIChatCompletionClient


async def main():
    print("Connecting to OpenAI using Chat Completions...")

    client = OpenAIChatCompletionClient(
        model="gpt-4.1-mini"
    )

    agent = Agent(
        client=client,
        name="HelloOpenAIAgent",
        instructions=(
            "You are a helpful AI assistant. "
            "Give clear and concise answers."
        ),
    )

    response = await agent.run(
        "Hello! Introduce yourself and explain what you can do."
    )

    print("\nAgent response:")
    print(response.text)


if __name__ == "__main__":
    asyncio.run(main())
