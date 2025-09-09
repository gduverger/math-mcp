# app.py
# Minimal Math MCP server (Streamable HTTP) using the official Python SDK.
# Exposes deterministic math tools with decimal precision.
# Runs on Railway with: python app.py

import os
from decimal import Decimal, InvalidOperation, getcontext
from typing import List

from mcp.server.fastmcp import FastMCP

# Increase precision (change if you need more)
getcontext().prec = 50

mcp = FastMCP(name="math-mcp")

def _dec(x) -> Decimal:
    # Accepts str | int | float; converts to Decimal safely
    if isinstance(x, Decimal):
        return x
    try:
        return Decimal(str(x))
    except (InvalidOperation, ValueError, TypeError):
        raise ValueError(f"Invalid number: {x!r}")

@mcp.tool()
def add(a: str | int | float, b: str | int | float) -> dict:
    """Add two numbers (arbitrary precision)."""
    return {"result": str(_dec(a) + _dec(b))}

@mcp.tool()
def sub(a: str | int | float, b: str | int | float) -> dict:
    """Subtract b from a."""
    return {"result": str(_dec(a) - _dec(b))}

@mcp.tool()
def mul(a: str | int | float, b: str | int | float) -> dict:
    """Multiply two numbers."""
    return {"result": str(_dec(a) * _dec(b))}

@mcp.tool()
def div(a: str | int | float, b: str | int | float) -> dict:
    """Divide a by b (error on division by zero)."""
    db = _dec(b)
    if db == 0:
        raise ValueError("Division by zero")
    return {"result": str(_dec(a) / db)}

@mcp.tool()
def pow(base: str | int | float, exp: str | int | float) -> dict:
    """Compute base**exp. (exp is treated as integer if it looks like one; otherwise uses Decimal power)"""
    b = _dec(base)
    e_str = str(exp)
    try:
        e_int = int(e_str)
        return {"result": str(b ** e_int)}
    except ValueError:
        # Decimal supports fractional powers for positive bases
        return {"result": str(b.__pow__(_dec(exp)))}

@mcp.tool()
def sum(values: List[str | int | float]) -> dict:
    """Sum a list of numbers."""
    if not values:
        raise ValueError("values must be a non-empty list")
    total = Decimal(0)
    for v in values:
        total += _dec(v)
    return {"result": str(total)}

@mcp.tool()
def mean(values: List[str | int | float]) -> dict:
    """Average of a list of numbers."""
    if not values:
        raise ValueError("values must be a non-empty list")
    total = Decimal(0)
    for v in values:
        total += _dec(v)
    return {"result": str(total / Decimal(len(values)))}

if __name__ == "__main__":
    # Make it Railway-friendly:
    # - Bind 0.0.0.0
    # - Use $PORT assigned by the platform (default 8000 locally)
    mcp.settings.host = "0.0.0.0"
    mcp.settings.port = int(os.environ.get("PORT", "8000"))

    # Streamable HTTP puts the MCP endpoint at /mcp by default.
    # You can change with: mcp.settings.streamable_http_path = "/"
    mcp.run(transport="streamable-http")
