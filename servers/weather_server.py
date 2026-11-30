from typing import List
from mcp.server.fastmcp import FastMCP

ncp = FastMCP("Weather")


@ncp.tool()
async def get_weather(location: str) -> str:
    """Get weather for location."""
    return "It's always sunny in New York"


if __name__ == "__main__":
    ncp.run(transport="sse")
