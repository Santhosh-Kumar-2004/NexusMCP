#!/usr/bin/env python3
"""Inspect request params types."""

from mcp import types
import inspect

# Check ListToolsRequest
print("=== ListToolsRequest ===")
print(f"Request: {inspect.signature(types.ListToolsRequest)}")
req = types.ListToolsRequest()
print(f"params property: {type(req.params)}")
print(f"params type: {types.ListToolsRequest.model_fields['params'].annotation}")

# Check what the handler should do
print("\n=== ListToolsRequestParams (if exists) ===")
print([x for x in dir(types) if 'ListToolsRequestParams' in x or 'PaginatedRequestParams' in x])
print(inspect.signature(types.PaginatedRequestParams))

# Check CallToolRequest
print("\n=== CallToolRequest ===")
print(f"Request: {inspect.signature(types.CallToolRequest)}")
print([x for x in dir(types) if 'CallToolRequestParams' in x])
print(inspect.signature(types.CallToolRequestParams))

# Check what params_type to use
print("\n=== RequestHandler import ===")
from mcp.server import RequestHandler
print(f"RequestHandler: {RequestHandler}")
print(inspect.signature(RequestHandler))
