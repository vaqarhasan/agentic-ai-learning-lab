import logging
from mcp.server.mcpserver import MCPServer

# Keep application logs on stderr; stdout is not used for HTTP protocol traffic.
logging.basicConfig(level=logging.INFO)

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

@mcp.tool()
def greet(name: str) -> str:
    """Use to Greetings."""
    return f"Greeting to {name}"


@mcp.tool()
def welcome(name: str) -> str:
    """Use to Welcome."""
    return f"Welcome to {name}"

if __name__ == "__main__":
    logging.info("Starting Math MCP Server on 127.0.0.1:8000")
    mcp.run(
        transport="streamable-http",
        host="127.0.0.1",
        port=8000,
    )
