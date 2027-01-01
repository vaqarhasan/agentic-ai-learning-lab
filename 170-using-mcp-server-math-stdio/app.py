import asyncio
import os
from pathlib import Path

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.mcp import MCPAdapter
from langchain_openai import ChatOpenAI

BASE_DIR = Path(__file__).resolve().parent
SERVER_PATH = BASE_DIR / "mcpserver" / "math_server.py"

async def main() -> None:
    load_dotenv()

    print("\nConnecting to Math MCP Server using STDIO...")

    async with MCPAdapter(SERVER_PATH) as adapter:
        tools = await adapter.list_tools()

        print("\nAvailable MCP tools:")
        for tool in tools:
            print(f"- {tool.name}: {tool.description}")

        model = ChatOpenAI(model="gpt-4.1", temperature=0)

        agent = create_agent(
            model=model,
            tools=tools,
            system_prompt=(
                "You are a mathematical assistant. Use the available MCP "
                "calculator tools for calculations. Do not guess results. "
                "Explain answers clearly."
            ),
        )

        questions = [
            "What xnumadd of 25,15?"
        ]

        for question in questions:
            print("\n" + "=" * 50)
            print("USER:", question)

            result = await agent.ainvoke(
                {"messages": [{"role": "user", "content": question}]}
            )
            print("AI:", result["messages"][-1].content)


if __name__ == "__main__":
    asyncio.run(main())
