from langchain.messages import HumanMessage
from langchain_mcp_adapters.tools import load_mcp_tools
from langchain.agents import create_agent
from langchain_ollama import ChatOllama
import asyncio
from dotenv import load_dotenv

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

load_dotenv()

llm = ChatOllama(model="gemma4:e4b")

stdio_server_params = StdioServerParameters(
    command="python",
    args=["C:/Projects/AIML/langchain-mcp-adapter/servers/math_server.py"],
)


async def main():
    print("----MCP client----")
    async with stdio_client(stdio_server_params) as (read, write):
        async with ClientSession(read_stream=read, write_stream=write) as session:
            await session.initialize()
            print("Session initialised")
            tools = await load_mcp_tools(session=session)

            agent = create_agent(llm, tools=tools)

            result = await agent.ainvoke({"messages": [HumanMessage(content="What is 2*7+199")]})
            print(result["messages"][-1].content)


if __name__ == "__main__":
    asyncio.run(main())
