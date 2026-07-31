"""
FastAPI application with MCP Server integration.

This module creates and configures the FastAPI application that serves
as the HTTP host for the MCP (Model Context Protocol) server using the
official MCP SDK's StreamableHTTP transport.

The MCP server is mounted at /mcp endpoint and handles all protocol communication.
The MCP SDK handles the JSON-RPC protocol internally.

Architecture:
- FastAPI is the HTTP framework
- MCP Server handles the protocol logic (via official SDK)
- StreamableHTTP transport handles HTTP/SSE communication
- Request handlers route to tool implementations
"""

import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.config import settings
from app.mcp_server import get_mcp_server


# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


# Lifecycle management for the FastAPI application
@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Manage application startup and shutdown events.
    
    This context manager ensures proper initialization of the MCP server
    during application startup.
    """
    # Startup
    logger.info(f"Starting {settings.app_name} v{settings.app_version}")
    logger.info(f"MCP Server: {settings.mcp_server_name} v{settings.mcp_server_version}")
    
    # Initialize MCP server (lazy loaded on first access)
    mcp_server = get_mcp_server()
    logger.info("MCP server initialized and ready for connections")
    
    yield
    
    # Shutdown
    logger.info(f"Shutting down {settings.app_name}")


# Create FastAPI application instance
app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="Production-ready MCP Server with official FastAPI/Starlette integration",
    lifespan=lifespan,
)


# ===== Health Check Endpoint =====
@app.get("/health", tags=["Health"])
async def health_check() -> dict[str, str]:
    """
    Health check endpoint for monitoring and load balancers.
    
    Returns:
        dict: Status information about the application.
    """
    return {
        "status": "healthy",
        "app": settings.app_name,
        "version": settings.app_version,
    }


# ===== Root Endpoint =====
@app.get("/", tags=["Root"])
async def root() -> dict:
    """
    Root endpoint providing server information.
    
    Returns:
        dict: Information about the MCP server and available endpoints.
    """
    return {
        "name": settings.app_name,
        "version": settings.app_version,
        "mcp_server": {
            "name": settings.mcp_server_name,
            "version": settings.mcp_server_version,
        },
        "endpoints": {
            "health": "/health",
            "mcp": "/mcp (MCP protocol via StreamableHTTP)",
            "docs": "/docs",
            "openapi": "/openapi.json",
        }
    }


# ===== Mount MCP Server =====
# Get the MCP server and mount its Starlette app at /mcp
# The official SDK provides streamable_http_app() which returns a Starlette app
# that handles the MCP protocol via HTTP/SSE transport
mcp_server = get_mcp_server()
mcp_app = mcp_server.streamable_http_app()
app.mount("/mcp", mcp_app)


if __name__ == "__main__":
    """
    Run the FastAPI application using Uvicorn.
    
    Execute with:
        uvicorn app.main:app --reload
    
    Access at:
        http://localhost:8001
        http://localhost:8001/docs (API documentation)
        ws://localhost:8001/mcp (MCP protocol)
    """
    import uvicorn
    
    uvicorn.run(
        app,
        host=settings.host,
        port=settings.port,
        log_level="info" if not settings.debug else "debug",
    )
