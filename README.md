# Test Automation Using MCP

This project contains MCP (Model Context Protocol) servers and a comprehensive Python client for intelligent test automation, including Playwright automation, Excel operations, and SQL database operations.

## 🚀 MCP Python Client

**A powerful and flexible Python client for interacting with MCP servers!**

The client provides:
- 🔌 **Multi-Server Support**: Connect to multiple MCP servers simultaneously
- 🛠️ **Tool Execution**: Call tools from any connected MCP server
- 🤖 **LangGraph Agent**: AI-powered agent that orchestrates multiple MCP tools
- 🎨 **Streamlit UI**: Beautiful web interface for interactive automation
- 📦 **Resource Management**: Read and list resources from MCP servers
- 💬 **Prompt Support**: Access and use prompts from MCP servers

### Quick Start

```bash
# Install dependencies
uv sync

# Run the simple example
python main.py

# Or run the Streamlit UI
python main.py --streamlit

# Or test the client
python client/test_client.py
```

### Usage Examples

**1. Simple Client Usage:**
```python
from client.mcp_client import MCPClient

async def main():
    client = MCPClient()
    
    # Connect to Excel server
    await client.connect_to_server(
        "excel", "python", ["server/mcp/excel_mcp_server.py"]
    )
    
    # List and call tools
    tools = await client.list_tools("excel")
    result = await client.call_tool("excel", "read_excel_sheet", {
        "file_path": "server/demo_data.xlsx"
    })
```

**2. AI Agent with LangGraph:**
```python
from client.langgraph_agent import MCPLangGraphAgent

async def main():
    agent = MCPLangGraphAgent()
    await agent.add_mcp_server("excel", "python", ["server/mcp/excel_mcp_server.py"])
    
    # Use natural language!
    response = await agent.run("Read the first 10 rows from demo_data.xlsx")
    print(response)
```

**3. Interactive Streamlit App:**
```bash
streamlit run client/app.py
```

See [client/README.md](client/README.md) for complete documentation.

## Features

### Playwright MCP Server
- **fill_registration_form**: Automates form filling on the registration page
  - Opens browser to http://localhost:5173/register
  - Fills username, email, password, and confirm password fields
  - Clicks the submit button
  - Returns success status and navigation details

- **close_playwright_browser**: Closes the browser instance when done

### SQL MCP Server
- **fetch_users**: Retrieves all users from the database
- **fetch_user_by_id**: Retrieves a specific user by ID

## Setup

1. Install dependencies:
```bash
uv sync
```

2. Install Playwright browsers:
```bash
uv run playwright install chromium
```

## Running the Servers

### Playwright MCP Server
```bash
uv run python playwright_mcp_server.py
```

### SQL MCP Server
```bash
uv run python sql_server.py
```

## Usage Example

### Playwright Automation Tool

The `fill_registration_form` tool accepts the following parameters:

- `username` (required): Username for registration
- `email` (required): Email address
- `password` (required): Password
- `confirm_password` (required): Password confirmation
- `url` (optional): Registration page URL (default: http://localhost:5173/register)

Example response:
```json
{
  "success": true,
  "message": "Form submitted successfully. Current URL: http://localhost:5173/dashboard",
  "data": {
    "username": "testuser",
    "email": "test@example.com",
    "final_url": "http://localhost:5173/dashboard"
  }
}
```

## Notes

- The Playwright browser runs in non-headless mode so you can see the automation in action
- The browser instance is reused across multiple tool calls for efficiency
- Use `close_playwright_browser` tool when you're done to clean up resources
- Form field selectors are flexible and try multiple common patterns to locate fields
- Adjust the selectors in the code if your form uses different field names or IDs

## Configuration

### Playwright
The browser is configured to run in non-headless mode. To change this, modify the `launch` settings in `playwright_mcp_server.py`:

```python
cls._browser = cls._playwright.chromium.launch(headless=True)  # Set to True for headless
```

### Database
Update the database configuration in `sql_server.py` if needed:

```python
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "rootpassword",
    "database": "form_logic_automation",
}
```
