#!/usr/bin/env python3
"""Inspect MCP response types."""

from mcp import types
import inspect

# Check ListToolsResult to understand structure
print("=== ListToolsResult ===")
print(inspect.signature(types.ListToolsResult))

# Check CallToolResultContent
print("\n=== CallToolResultContent types ===")
print([x for x in dir(types) if 'CallToolResult' in x or 'ToolResultContent' in x])

# Check ToolResultContent
print("\n=== ToolResultContent ===")
print(inspect.signature(types.ToolResultContent))

# Check TextContent
print("\n=== TextContent ===")
print(inspect.signature(types.TextContent))

# Check ErrorData
print("\n=== ErrorData ===")
print(inspect.signature(types.ErrorData))
