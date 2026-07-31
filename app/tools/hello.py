"""
Hello tool definition.

This module defines a simple test tool to verify tool registration works correctly.
"""

from mcp import types


def get_hello_tool() -> types.Tool:
    """
    Create and return the Hello tool definition.
    
    Returns:
        types.Tool: The Hello tool that accepts a name and returns a greeting.
    """
    return types.Tool(
        name="hello",
        description="A simple greeting tool that says hello to a name",
        inputSchema={
            "type": "object",
            "properties": {
                "name": {
                    "type": "string",
                    "description": "The name to greet"
                }
            },
            "required": ["name"]
        }
    )


async def execute_hello_tool(name: str) -> str:
    """
    Execute the hello tool.
    
    Args:
        name: The name to greet.
    
    Returns:
        str: A greeting message.
    """
    return f"Hello {name}"
