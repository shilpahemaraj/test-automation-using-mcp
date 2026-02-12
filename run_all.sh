#!/bin/bash

# Complete startup script: Start servers, then client
# Make this script executable: chmod +x run_all.sh

BASE_DIR="/Users/shilpah/Documents/projects/test-automation-using-mcp"
UV_CMD="/Users/shilpah/.local/bin/uv"

echo "🚀 Starting Multi-MCP Agent System..."
echo ""

# Start all MCP servers in background
echo "Step 1: Starting MCP Servers..."
$UV_CMD run --frozen --with "mcp[cli]" --with pymysql mcp run "$BASE_DIR/server/mcp/sql_mcp_server.py" > /tmp/sql_mcp_server.log 2>&1 &
SQL_PID=$!

$UV_CMD run --frozen --with "mcp[cli]" --with playwright mcp run "$BASE_DIR/server/mcp/playwright_mcp_server.py" > /tmp/playwright_mcp_server.log 2>&1 &
PLAYWRIGHT_PID=$!

$UV_CMD run --frozen --with "mcp[cli]" --with openpyxl mcp run "$BASE_DIR/server/mcp/excel_mcp_server.py" > /tmp/excel_mcp_server.log 2>&1 &
EXCEL_PID=$!

echo "  ✓ SQL Server (PID: $SQL_PID)"
echo "  ✓ Playwright Server (PID: $PLAYWRIGHT_PID)"
echo "  ✓ Excel Server (PID: $EXCEL_PID)"
echo ""

# Wait a moment for servers to initialize
echo "Step 2: Waiting for servers to initialize..."
sleep 3
echo "  ✓ Servers ready"
echo ""

# Save PIDs to a file for cleanup
echo "$SQL_PID $PLAYWRIGHT_PID $EXCEL_PID" > /tmp/mcp_server_pids.txt

# Start the Streamlit client
echo "Step 3: Starting Streamlit Client..."
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "  🌐 Streamlit will open in your browser automatically"
echo "  📝 Server logs are in /tmp/*_mcp_server.log"
echo "  🛑 Press Ctrl+C to stop the client"
echo "  🧹 Run ./stop_servers.sh to stop all servers"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""

cd "$BASE_DIR"
$BASE_DIR/.venv/bin/streamlit run client/mcp_client.py

# Cleanup on exit
echo ""
echo "Client stopped. Servers are still running."
echo "To stop servers, run: ./stop_servers.sh"
