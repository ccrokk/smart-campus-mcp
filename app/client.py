import asyncio
import json
import sys
from fastmcp import Client
from fastmcp.client.transports import StdioTransport

SERVER_URL = "http://127.0.0.1:8000/mcp"
MCP_TRANSPORT = "http"  # Choose "http" or "stdio" for the notebook examples.
SERVER_SCRIPT = "server.py"
server_target = SERVER_URL if MCP_TRANSPORT == "http" else StdioTransport(
    command=sys.executable,
    args=[SERVER_SCRIPT, "--transport", "stdio"],
    keep_alive=False,  # Close the server subprocess after each client session.
)

def tool_schema(tool):
    """Read the input schema exposed by the installed MCP SDK."""
    if hasattr(tool, "input_schema"):
        return tool.input_schema
    return tool.inputSchema

async def main():
    async with Client(server_target) as client:
        campus_tools = await client.list_tools()  # Discover this server's tools.
        for tool in campus_tools:
            print(tool.name, json.dumps(tool_schema(tool), indent=2))


asyncio.run(main())