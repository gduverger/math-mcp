# math-mcp (Python)

A tiny **Math MCP** server (Python) with precise decimal math. Streams over **Streamable HTTP** at `/mcp`.

## Tools
- `add(a,b)`  → {"result": "..."}
- `sub(a,b)`
- `mul(a,b)`
- `div(a,b)`  (error on /0)
- `pow(base,exp)`
- `sum(values: list)`
- `mean(values: list)`

## Run locally
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python app.py
# Serves on http://localhost:8000/mcp
