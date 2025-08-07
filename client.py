from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.prebuilt import create_react_agent
from langchain_groq import ChatGroq

from dotenv import load_dotenv
load_dotenv()

import asyncio

async def main():

    client = MultiServerMCPClient(
        {
            "math": {
                "command": "python",
                "args": ["matserver.py"],
                "transport": "stdio"
            },
            "weather": {
                "url": "http://localhost:8000/mcp",
                "transport": "streamable_http"
            }
        }
    )

    import os
    os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")

    print("Getting tools...")
    tools = await client.get_tools()
    print("Tools loaded:", tools)
    model = ChatGroq(model = "qwen/qwen3-32b")
    print("Model loaded")
    agent = create_react_agent(
        model=model,
        tools=tools,
        verbose=True
    )

    math_response = await agent.ainvoke(
        {"messages": [{"role": "user", "content": "What is 2 multiply 3?"}]}
    )

    print("Math response:", math_response['messages'][-1].content)

asyncio.run(main())