"""
MCP Server initialization and configuration module.

This module creates and configures the MCP (Model Context Protocol) server
instance using the official MCP SDK. It sets up request handlers for the
MCP protocol and registers available tools.

The server handles:
- initialize: Client initialization
- tools/list: Listing available tools
- tools/call: Tool invocation

Tool implementations are kept separate in the tools/ module.
"""

import logging
from typing import Any

from mcp.server import Server, ServerRequestContext
from mcp import types

from app.config import settings
from app.tools import get_hello_tool, execute_hello_tool


# Configure logging for the MCP server
logger = logging.getLogger(__name__)


def create_mcp_server() -> Server:
    """
    Create and initialize the MCP server instance.
    
    Uses the official MCP SDK to create a server with proper metadata
    and capabilities configuration.
    
    Returns:
        Server: A configured MCP server instance ready for request handling.
    
    Raises:
        Exception: If server initialization fails.
    """
    try:
        # Create MCP server instance with application metadata
        server = Server(
            name=settings.mcp_server_name,
            version=settings.mcp_server_version,
        )
        
        logger.info(f"MCP Server created: {settings.mcp_server_name} v{settings.mcp_server_version}")
        
        return server
        
    except Exception as e:
        logger.error(f"Failed to create MCP server: {e}")
        raise


def setup_mcp_request_handlers(server: Server) -> None:
    """
    Set up MCP server request handlers using the official SDK API.
    
    This function registers handlers for the MCP protocol messages:
    - tools/list: Return list of available tools
    - tools/call: Execute tool calls
    
    Note: Initialize is handled automatically by the MCP SDK.
    
    Args:
        server: The MCP server instance to configure.
    """
    
    # ===== List Tools Handler =====
    async def handle_list_tools(
        params: types.PaginatedRequestParams,
        context: ServerRequestContext
    ) -> types.ListToolsResult:
        """
        Handle tools/list request.
        
        Returns the list of available tools that this server can execute.
        
        Args:
            params: The list tools request parameters.
            context: The server request context.
        
        Returns:
            types.ListToolsResult: List of available tools.
        """
        logger.info("Client requested list of tools")
        
        # Define available tools
        tools = [
            get_hello_tool(),
            # Additional tools will be registered here in the future
        ]
        
        return types.ListToolsResult(tools=tools)
    
    # Register the tools/list handler
    server.add_request_handler(
        "tools/list",
        types.PaginatedRequestParams,
        handle_list_tools
    )
    logger.info("Registered handler for tools/list")
    
    # ===== Call Tool Handler =====
    async def handle_call_tool(
        params: types.CallToolRequestParams,
        context: ServerRequestContext
    ) -> types.CallToolResult:
        """
        Handle tools/call request.
        
        Executes the requested tool with the provided arguments.
        
        Args:
            params: The call tool request parameters.
            context: The server request context.
        
        Returns:
            types.CallToolResult: The tool execution result.
        """
        tool_name = params.name
        tool_args = params.arguments or {}
        
        logger.info(f"Tool call received: {tool_name} with args: {tool_args}")
        
        try:
            # Route tool calls to appropriate implementations
            if tool_name == "hello":
                name = tool_args.get("name", "Unknown")
                result = await execute_hello_tool(name)
                return types.CallToolResult(
                    content=[
                        types.TextContent(
                            type="text",
                            text=result
                        )
                    ],
                    isError=False
                )
            else:
                error_msg = f"Tool '{tool_name}' not found"
                logger.error(error_msg)
                return types.CallToolResult(
                    content=[
                        types.TextContent(
                            type="text",
                            text=error_msg
                        )
                    ],
                    isError=True
                )
        
        except Exception as e:
            error_msg = f"Error executing tool '{tool_name}': {str(e)}"
            logger.error(error_msg)
            return types.CallToolResult(
                content=[
                    types.TextContent(
                        type="text",
                        text=error_msg
                    )
                ],
                isError=True
            )
    
    # Register the tools/call handler
    server.add_request_handler(
        "tools/call",
        types.CallToolRequestParams,
        handle_call_tool
    )
    logger.info("Registered handler for tools/call")
    
    logger.info("All MCP server request handlers registered")


# Global MCP server instance (initialized on first use)
_mcp_server: Server | None = None


def get_mcp_server() -> Server:
    """
    Get or create the global MCP server instance.
    
    This function implements lazy initialization of the MCP server,
    ensuring the server is created and configured only once.
    
    Returns:
        Server: The MCP server instance with handlers configured.
    """
    global _mcp_server
    
    if _mcp_server is None:
        _mcp_server = create_mcp_server()
        setup_mcp_request_handlers(_mcp_server)
    
    return _mcp_server
