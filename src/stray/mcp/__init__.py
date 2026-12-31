"""MCP (Model Context Protocol) layer for Stray."""

from stray.mcp.client import MCPClient
from stray.mcp.protocol import MCPError, MCPNotification, MCPRequest, MCPResponse
from stray.mcp.server import MCPServer
from stray.mcp.transport import (
    InProcessTransport,
    MCPTransport,
    SSETransport,
    StdioTransport,
    StreamableHTTPTransport,
)

__all__ = [
    "MCPClient",
    "MCPError",
    "MCPNotification",
    "MCPRequest",
    "MCPResponse",
    "MCPServer",
    "MCPTransport",
    "InProcessTransport",
    "SSETransport",
    "StdioTransport",
    "StreamableHTTPTransport",
]
