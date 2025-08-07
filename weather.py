from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Weather")

@mcp.tool()
async def get_weather(location: str) -> str:
    """Get the weather location."""
    print(f"get_weather called with: {location}")
    return "It's always raining in California"

if __name__ == "__main__":
    mcp.run(transport="streamable-http")