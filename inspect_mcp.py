#!/usr/bin/env python3
"""Inspect the MCP SDK to understand available APIs."""

from mcp.server import Server
from mcp.server.streamable_http import StreamableHTTPServerTransport
from mcp import types
import inspect

# Check Server.streamable_http_app
print("=== Server.streamable_http_app ===")
s = Server("test")
print(f"Type: {type(s.streamable_http_app)}")
print(f"Callable: {callable(s.streamable_http_app)}")
if hasattr(s.streamable_http_app, '__doc__'):
    print(f"Doc: {s.streamable_http_app.__doc__}")

# Check StreamableHTTPServerTransport
print("\n=== StreamableHTTPServerTransport ===")
print(f"Methods: {[x for x in dir(StreamableHTTPServerTransport) if not x.startswith('_')]}")

# Check how handlers work
print("\n=== Server Handlers ===")
print("add_request_handler signature:", inspect.signature(s.add_request_handler))

# Check Tool definition
print("\n=== Tool Definition ===")
print("Tool signature:", inspect.signature(types.Tool))

# Check ListToolsRequest and CallToolRequest
print("\n=== Request Types ===")
print("ListToolsRequest:", inspect.signature(types.ListToolsRequest))
print("CallToolRequest:", inspect.signature(types.CallToolRequest))

# Check TextContent
print("\n=== Response Types ===")
print("TextContent:", inspect.signature(types.TextContent))
