# How an MCP server works

MCP (Model Context Protocol, https://modelcontextprotocol.io) is a standard way for an AI app to
discover and call tools.

```
You ──> AI app (MCP client) ──> your MCP server ──> platform API
                                  tools + auth
```

Your server provides:

- **Instructions**: a short note to the model about the order of calls and the traps.
- **Tools**: functions with a name, typed arguments and a description.

The model reads these, picks a tool, fills the arguments and reads the JSON you return. It never
sees your keys.

## The smallest server

We use Python and [FastMCP](https://gofastmcp.com).

```python
from fastmcp import FastMCP

mcp = FastMCP("demo", instructions="Call list_accounts first.")

@mcp.tool()
def list_accounts() -> dict:
    """Ad accounts I can read."""
    return {"accounts": [{"id": "1", "name": "Demo"}]}

mcp.run()   # stdio
```

The function name, type hints and docstring become what the model sees. Write them for the model.

## Two ways to run

| | Local (stdio) | Hosted (HTTP) |
|---|---|---|
| Who uses it | You | Your team |
| Where | Your laptop; the AI app starts it | A server with HTTPS |
| Sign-in | None, keys in `.env` | Required |
| Good for | Building and testing | Daily use |

Build local first. [template/server.py](../template/server.py) does both with one switch, `MCP_MODE`.
