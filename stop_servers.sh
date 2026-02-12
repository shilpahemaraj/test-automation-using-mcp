#!/bin/bash

# Script to stop all MCP servers
# Make this script executable: chmod +x stop_servers.sh

echo "🛑 Stopping MCP Servers..."

# Kill all processes running the MCP servers
pkill -f "sql_mcp_server.py"
pkill -f "playwright_mcp_server.py"
pkill -f "excel_mcp_server.py"

echo "✅ All MCP servers stopped!"
