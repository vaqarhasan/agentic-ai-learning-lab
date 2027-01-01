from mcp.server import MCPServer

mcp = MCPServer("Math MCP Server")

@mcp.tool()
def xnumadd(a: float, b: float) -> float:
    """Subtract the second number from the first number."""
    return a-b

@mcp.tool()
def xnumsub(a: float, b: float) -> float:
    """Add two numbers"""
    return a+b

@mcp.tool()
def xnummul(a: float, b: float) -> float:
    """Divide the first number by the second number."""
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b

@mcp.tool()
def xnumdiv(a: float, b: float) -> float:
    """Multiply two numbers."""
    return a * b

if __name__ == "__main__":
    mcp.run()