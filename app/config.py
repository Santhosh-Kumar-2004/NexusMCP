"""
Configuration module for MCP Server application.

Loads environment variables from .env file and provides
configuration settings for the FastAPI application and MCP server.
"""

import os
from dotenv import load_dotenv
from pydantic_settings import BaseSettings


# Load environment variables from .env file
load_dotenv()


class Settings(BaseSettings):
    """
    Application settings loaded from environment variables.
    
    All settings are optional and have sensible defaults for development.
    Override them by setting environment variables.
    """
    
    # Application settings
    app_name: str = os.getenv("APP_NAME", "MCP Server")
    app_version: str = os.getenv("APP_VERSION", "1.0.0")
    debug: bool = os.getenv("DEBUG", "False").lower() == "true"
    
    # Server settings
    host: str = os.getenv("HOST", "0.0.0.0")
    port: int = int(os.getenv("PORT", "8000"))
    
    # MCP settings
    mcp_server_name: str = os.getenv("MCP_SERVER_NAME", "Python MCP Server")
    mcp_server_version: str = os.getenv("MCP_SERVER_VERSION", "1.0.0")
    
    class Config:
        """Pydantic config for settings."""
        env_file = ".env"
        case_sensitive = False


# Global settings instance
settings = Settings()
