#!/usr/bin/env python3
"""Test proper add_request_handler usage."""

from mcp.server import Server, ServerRequestContext
from mcp import types

server = Server("test")

# Try registering tools/list
async def handle_list_tools(params: types.PaginatedRequestParams, context: ServerRequestContext) -> types.ListToolsResult:
    return types.ListToolsResult(tools=[])

# Register it
try:
    server.add_request_handler(
        "tools/list",
        types.PaginatedRequestParams,
        handle_list_tools
    )
    print("✓ Successfully registered tools/list handler")
except Exception as e:
    print(f"✗ Error: {e}")
    print(f"Error type: {type(e)}")
    
# Try registering tools/call
async def handle_call_tool(params: types.CallToolRequestParams, context: ServerRequestContext) -> types.CallToolResult:
    return types.CallToolResult(content=[], isError=False)

try:
    server.add_request_handler(
        "tools/call",
        types.CallToolRequestParams,
        handle_call_tool
    )
    print("✓ Successfully registered tools/call handler")
except Exception as e:
    print(f"✗ Error: {e}")
    print(f"Error type: {type(e)}")
