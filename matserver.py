from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Math")

@mcp.tool()
async def add(a: int, b: int) -> int:
    print(f"add called with: {a}, {b}")
    """Adds two numbers."""
    return a + b


@mcp.tool()
async def multiply(a: int, b: int) -> int:
    print(f"multiply called with: {a}, {b}")
    """Multiplies two numbers."""
    return a * b

if __name__ == "__main__":
    print("Math server starting...")
    mcp.run(transport="stdio")