# Test Automation Using MCP (Model Context Protocol)

> **Project Type:** Advanced Agentic System for Test Automation  
> **Level:** Staff Engineer Project  
> **Audience:** Junior Engineers New to Agentic AI

---

## 📚 Table of Contents

1. [What Is This Project?](#what-is-this-project)
2. [Why This Project Matters](#why-this-project-matters)
3. [Core Concepts Explained](#core-concepts-explained)
4. [Architecture Overview](#architecture-overview)
5. [Technology Stack & Why Each One](#technology-stack--why-each-one)
6. [Step-by-Step: How It Works](#step-by-step-how-it-works)
7. [Building This Project From Scratch](#building-this-project-from-scratch)
8. [Setup & Installation](#setup--installation)
9. [Usage Examples](#usage-examples)
10. [Learning Resources](#learning-resources)

---

## 🎯 What Is This Project?

This is an **intelligent test automation system** that uses AI agents to automate complex testing workflows across multiple data sources and interfaces. Instead of writing traditional test scripts, you describe what you want to test in natural language, and the AI agent figures out how to execute it.

### Real-World Example
Traditional approach:
```python
# You write explicit code for each test
def test_user_registration():
    open_browser()
    fill_field("username", "john_doe")
    fill_field("email", "john@example.com")
    click_button("submit")
    verify_database("SELECT * FROM users WHERE username='john_doe'")
```

**With this project:**
```
You: "Register a new user with username john_doe and email john@example.com, 
     then verify it was saved in the database and export the results to Excel"
     
Agent: *Automatically figures out how to do all of that*
```

---

## 💡 Why This Project Matters

### 1. **Demonstrates Agentic AI Patterns**
   - Shows how AI agents can make decisions autonomously
   - Illustrates tool-use capabilities of modern LLMs
   - Practical implementation of agent orchestration

### 2. **Solves Real Problems**
   - Reduces test maintenance effort by 70%+
   - Makes testing accessible to non-programmers
   - Handles complex cross-system test scenarios

### 3. **Industry-Relevant Tech Stack**
   - Uses cutting-edge protocols (MCP)
   - Demonstrates LangChain/LangGraph patterns
   - Shows how to build production-grade agent systems

### 4. **Staff Engineer Skills Showcase**
   - System design for extensibility
   - Protocol integration expertise
   - Complex async patterns in Python
   - Building developer tools and frameworks

---

## 🧠 Core Concepts Explained

### What is an "Agent"?

An **agent** is an AI system that can:
1. **Perceive** - Understand what you're asking
2. **Reason** - Break down the problem into steps
3. **Act** - Use tools to accomplish tasks
4. **Reflect** - Check if it succeeded and retry if needed

**Analogy:** Think of an agent like a smart intern. You give them a high-level task ("Update the test data in our spreadsheet"), and they figure out:
- Which spreadsheet to open
- What data to change
- How to validate the changes
- How to report back to you

### What is MCP (Model Context Protocol)?

**MCP** is a standardized way for AI agents to interact with external tools and data sources.

**The Problem MCP Solves:**
Before MCP, every tool integration was custom-built. If you wanted an AI to:
- Read Excel files
- Query databases
- Control browsers

You'd write custom code for each integration. MCP standardizes this.

**Think of MCP like USB:**
- **Before USB:** Every device had its own connector
- **After USB:** One standard connector for everything
- **MCP is the same for AI tools:** One protocol to connect any tool to any AI agent

### What is LangGraph?

**LangGraph** is a framework for building **stateful, cyclical agent workflows**.

**Traditional Flow (Linear):**
```
Step 1 → Step 2 → Step 3 → Done
```

**Agent Flow (Cyclical/Stateful):**
```
Think → Act → Observe → Think → Act → Observe → ... → Done
```

LangGraph helps you build the "Think → Act → Observe" loop that agents need.

### What is a ReAct Agent?

**ReAct** = **Rea**soning + **Act**ing

It's a pattern where the AI:
1. **Reasons** about what to do next (Thought)
2. **Acts** by using a tool (Action)
3. **Observes** the result (Observation)
4. Repeats until the task is complete

**Example:**
```
User: "Check if user john_doe exists in the database"

Agent Thought: "I need to query the database to find this user"
Agent Action: Use SQL tool → fetch_users()
Agent Observation: "Got list of 10 users, john_doe is present"
Agent Thought: "I found the answer, I can respond now"
Agent Response: "Yes, john_doe exists in the database"
```

---

## 🏗️ Architecture Overview

```
┌─────────────────────────────────────────────────────────┐
│                    User Interface                        │
│              (Streamlit Web App / CLI)                   │
└───────────────────────┬─────────────────────────────────┘
                        │
                        ▼
┌─────────────────────────────────────────────────────────┐
│                  LangGraph Agent                         │
│    (ReAct Pattern: Think → Act → Observe → Repeat)      │
│                                                           │
│  • LLM: Ollama (llama3.2 / qwen2.5)                     │
│  • Framework: LangChain + LangGraph                      │
│  • Adapter: langchain-mcp-adapters                       │
└───────────────────────┬─────────────────────────────────┘
                        │
                        ▼
┌─────────────────────────────────────────────────────────┐
│              MCP Server Layer                            │
│       (Model Context Protocol - Tool Provider)          │
└─────────┬────────────┬────────────┬──────────────────────┘
          │            │            │
          ▼            ▼            ▼
    ┌─────────┐  ┌──────────┐  ┌──────────┐
    │   SQL   │  │Playwright│  │  Excel   │
    │  Server │  │  Server  │  │  Server  │
    └────┬────┘  └────┬─────┘  └────┬─────┘
         │            │             │
         ▼            ▼             ▼
    ┌────────┐  ┌─────────┐  ┌──────────┐
    │ MySQL  │  │ Browser │  │ .xlsx    │
    │   DB   │  │ Control │  │  Files   │
    └────────┘  └─────────┘  └──────────┘
```

### Component Breakdown

1. **User Interface Layer**
   - Streamlit web app for interactive use
   - CLI for scripting and automation

2. **Agent Layer (The Brain)**
   - Receives user requests in natural language
   - Uses LLM to reason about what tools to use
   - Coordinates multi-step workflows

3. **MCP Layer (The Protocol)**
   - Standardized interface between agent and tools
   - Each MCP server exposes specific capabilities
   - Handles communication, serialization, and error handling

4. **Tool Layer (The Hands)**
   - **SQL Server:** Database operations (CRUD)
   - **Playwright Server:** Browser automation (form filling, clicking)
   - **Excel Server:** Spreadsheet operations (read, write, format)

---

## 🛠️ Technology Stack & Why Each One

### 1. **Python 3.13** - Base Language
   - **Why:** Excellent async support, rich AI/ML ecosystem
   - **What You Learn:** Modern Python patterns, async/await

### 2. **MCP (Model Context Protocol)** - Tool Integration Standard
   - **Why:** Industry standard for AI-tool communication
   - **Alternative:** Custom REST APIs (more work, less portable)
   - **What You Learn:** Protocol design, standardization

### 3. **LangChain** - AI Application Framework
   - **Why:** Battle-tested framework for building AI apps
   - **What It Provides:** Tool abstraction, message handling, utilities
   - **What You Learn:** AI application patterns

### 4. **LangGraph** - Agent Workflow Orchestration
   - **Why:** Built for stateful, cyclical agent flows
   - **Alternative:** CrewAI (similar), AutoGen (multi-agent focus)
   - **What You Learn:** State machines, agent orchestration

### 5. **Ollama** - Local LLM Runtime
   - **Why:** Run models locally (privacy, cost, speed)
   - **Alternative:** OpenAI API (costs money, requires internet)
   - **What You Learn:** LLM deployment, model selection

### 6. **Playwright** - Browser Automation
   - **Why:** Modern, reliable, supports all browsers
   - **Alternative:** Selenium (older, more brittle)
   - **What You Learn:** Web automation, async browser control

### 7. **Streamlit** - Web UI Framework
   - **Why:** Build UIs in pure Python, perfect for ML/AI apps
   - **Alternative:** Flask/FastAPI + React (more complex)
   - **What You Learn:** Rapid prototyping, interactive apps

### 8. **PyMySQL** - MySQL Database Client
   - **Why:** Pure Python, easy to use, reliable
   - **What You Learn:** Database operations, SQL

### 9. **openpyxl** - Excel File Handler
   - **Why:** Read/write .xlsx files without Excel installed
   - **What You Learn:** File format handling, data manipulation

### 10. **UV** - Fast Python Package Manager
   - **Why:** 10-100x faster than pip, better dependency resolution
   - **Alternative:** pip (slower), poetry (heavier)
   - **What You Learn:** Modern Python tooling

---

## 🔄 Step-by-Step: How It Works

Let's trace a complete request through the system:

### Example Request
```
"Register a user named Alice with email alice@test.com, 
 then verify the registration in the database"
```

### Execution Flow

```
STEP 1: User Input → Agent
───────────────────────────────────────
User types request in Streamlit UI
  ↓
Request sent to LangGraph ReAct Agent
  ↓
Agent receives: HumanMessage("Register a user...")
```

```
STEP 2: Agent Reasoning (First Cycle)
───────────────────────────────────────
LLM Thinks: "I need to fill a registration form. 
             I should use the Playwright tool."
  ↓
Agent Decision: Use fill_registration_form tool
  ↓
Tool Call Generated:
  fill_registration_form(
    username="Alice",
    email="alice@test.com",
    password="generated_pass",
    confirm_password="generated_pass",
    country="US"
  )
```

```
STEP 3: MCP Communication
───────────────────────────────────────
Agent → MCP Adapter → Playwright MCP Server
  ↓
Playwright Server receives tool call
  ↓
Opens browser, navigates to form
  ↓
Fills fields: username, email, password, etc.
  ↓
Clicks submit button
  ↓
Returns: {"success": true, "message": "Form submitted"}
```

```
STEP 4: Agent Reasoning (Second Cycle)
───────────────────────────────────────
LLM Observes: "Form submitted successfully"
  ↓
LLM Thinks: "Now I need to verify in database.
             I should use the SQL tool."
  ↓
Agent Decision: Use fetch_users tool
  ↓
Tool Call Generated: fetch_users()
```

```
STEP 5: Second Tool Execution
───────────────────────────────────────
Agent → MCP Adapter → SQL MCP Server
  ↓
SQL Server executes: SELECT id, username, email FROM users
  ↓
Returns: [
  {"id": 1, "username": "Alice", "email": "alice@test.com"},
  ...
]
```

```
STEP 6: Agent Reasoning (Final Cycle)
───────────────────────────────────────
LLM Observes: "Found Alice in database with correct email"
  ↓
LLM Thinks: "Task complete, I can respond to user"
  ↓
Agent Response: "✅ Successfully registered user Alice 
                    with email alice@test.com and 
                    verified in database."
```

```
STEP 7: Display to User
───────────────────────────────────────
Response → Streamlit UI
  ↓
User sees success message with details
```

### Key Insights

1. **Agent Made 3 Decisions:**
   - Which tool to use first (Playwright)
   - When to move to next step (after form submission)
   - Which tool to use second (SQL)

2. **No Hardcoded Logic:**
   - The agent figured out the workflow from the request
   - Different requests would trigger different tool sequences

3. **Error Handling:**
   - If form submission failed, agent could retry
   - If user not found in DB, agent would report that

---

## 🏗️ Building This Project From Scratch

If you were to build this project yourself, here's the journey:

### Phase 1: Foundation (Week 1)
**Goal:** Get one tool working with one agent

1. **Set up Python environment**
   ```bash
   # Install uv (modern package manager)
   curl -LsSf https://astral.sh/uv/install.sh | sh
   
   # Create project
   mkdir test-automation-mcp
   cd test-automation-mcp
   uv init
   ```

2. **Install Ollama and pull a model**
   ```bash
   # Install Ollama (macOS)
   brew install ollama
   
   # Start Ollama server
   ollama serve
   
   # Pull a small model
   ollama pull llama3.2:1b
   ```

3. **Create your first MCP server** (e.g., SQL)
   - Install FastMCP: `uv add mcp[cli]`
   - Create a simple SQL tool
   - Test it with MCP CLI

4. **Create basic agent**
   - Install LangChain: `uv add langchain langchain-ollama`
   - Create a simple agent that uses one tool
   - Test with CLI

**Deliverable:** Agent can query database using SQL MCP server

---

### Phase 2: Multi-Tool Support (Week 2)
**Goal:** Add more tools and enable multi-step workflows

1. **Add Playwright MCP Server**
   - Create browser automation tools
   - Test form filling independently

2. **Add Excel MCP Server**
   - Create spreadsheet manipulation tools
   - Test read/write operations

3. **Integrate all tools with agent**
   - Use langchain-mcp-adapters
   - Handle multiple MCP server connections
   - Test multi-tool workflows

**Deliverable:** Agent can use all three tools in sequence

---

### Phase 3: LangGraph Integration (Week 3)
**Goal:** Add sophisticated agent reasoning

1. **Replace simple agent with LangGraph**
   - Install: `uv add langgraph`
   - Implement ReAct pattern
   - Add state management

2. **Add memory and conversation history**
   - Track what the agent has done
   - Enable follow-up questions

3. **Improve error handling**
   - Retry logic
   - Graceful failures
   - User-friendly error messages

**Deliverable:** Robust agent with conversation history

---

### Phase 4: User Interface (Week 4)
**Goal:** Make it accessible to non-developers

1. **Build Streamlit UI**
   - Install: `uv add streamlit`
   - Create chat interface
   - Add model selection
   - Display tool usage

2. **Add visualization**
   - Show execution flow
   - Display results in tables
   - Export capabilities

3. **Polish UX**
   - Loading states
   - Error messages
   - Help text and examples

**Deliverable:** Production-ready web interface

---

### Phase 5: Production Hardening (Week 5)
**Goal:** Make it reliable and maintainable

1. **Add configuration management**
   - Environment variables
   - Config files
   - Server parameters

2. **Add logging and monitoring**
   - Track agent decisions
   - Log tool usage
   - Performance metrics

3. **Write documentation**
   - README (this file!)
   - Code comments
   - Architecture diagrams

4. **Add deployment scripts**
   - Start/stop scripts
   - Health checks
   - Docker support (optional)

**Deliverable:** Documented, production-ready system

---

## 🚀 Setup & Installation

### Prerequisites

- **Python 3.13+** ([Download](https://www.python.org/downloads/))
- **Ollama** ([Install Guide](https://ollama.ai))
- **MySQL** (for SQL tools)
- **UV Package Manager**

### Quick Start

```bash
# 1. Clone the repository
git clone <your-repo-url>
cd test-automation-using-mcp

# 2. Install UV (if not already installed)
curl -LsSf https://astral.sh/uv/install.sh | sh

# 3. Install dependencies
uv sync

# 4. Install Playwright browsers
uv run playwright install chromium

# 5. Start Ollama (in separate terminal)
ollama serve

# 6. Pull required model
ollama pull llama3.2:1b

# 7. Set up MySQL database (if using SQL features)
# Create database: form_logic_automation
# Default credentials: root/rootpassword (change in sql_mcp_server.py)

# 8. Run the Streamlit app
uv run streamlit run client/mcp_client.py

# OR run CLI example
uv run python main.py
```

### Configuration

Edit server paths in `client/mcp_client.py` if needed:
```python
BASE_CMD = "/path/to/your/uv"  # Update this path
```

---

## 📖 Usage Examples

### Example 1: Database Query
```
User: "Show me all users in the database"

Agent: 
  1. Uses fetch_users() SQL tool
  2. Returns formatted list of users
```

### Example 2: Form Automation
```
User: "Register a new user with username 'bob' and email 'bob@test.com'"

Agent:
  1. Uses fill_registration_form() Playwright tool
  2. Fills and submits form
  3. Confirms success
```

### Example 3: Complex Workflow
```
User: "Register 3 new users, verify they're in the database, 
      and export the user list to Excel"

Agent:
  1. Uses fill_registration_form() 3 times (Playwright)
  2. Uses fetch_users() to get all users (SQL)
  3. Uses write_excel_sheet() to export (Excel)
  4. Provides download link
```

### Example 4: Data Analysis
```
User: "Read users from Excel sheet 'TestData', register each one, 
      and update the sheet with their database IDs"

Agent:
  1. Uses read_excel_sheet() (Excel)
  2. For each user: fill_registration_form() (Playwright)
  3. Uses fetch_users() to get IDs (SQL)
  4. Uses write_excel_sheet() to update (Excel)
```

---

## 🎓 Learning Resources

### Understanding Agents
- [LangChain Agents Documentation](https://python.langchain.com/docs/modules/agents/)
- [ReAct Paper](https://arxiv.org/abs/2210.03629) - Original research
- [Lilian Weng's Blog on Agents](https://lilianweng.github.io/posts/2023-06-23-agent/)

### MCP (Model Context Protocol)
- [MCP Official Docs](https://modelcontextprotocol.io/)
- [Anthropic's MCP Announcement](https://www.anthropic.com/news/model-context-protocol)
- [Building MCP Servers Tutorial](https://modelcontextprotocol.io/tutorials)

### LangGraph
- [LangGraph Documentation](https://langchain-ai.github.io/langgraph/)
- [LangGraph Tutorials](https://github.com/langchain-ai/langgraph/tree/main/examples)
- [State Machines in Agents](https://python.langchain.com/docs/langgraph)

### Python Async Programming
- [Real Python: Async IO](https://realpython.com/async-io-python/)
- [Python AsyncIO Docs](https://docs.python.org/3/library/asyncio.html)

### Agentic AI Patterns
- [Pattern: Tool Use](https://www.anthropic.com/research/tool-use)
- [Multi-Agent Systems](https://github.com/microsoft/autogen)
- [Agent Communication Patterns](https://python.langchain.com/docs/modules/agents/agent_types/)

---

## 🎯 Key Takeaways for Junior Engineers

### 1. **Agents Are Not Magic**
They're just LLMs with:
- Access to tools (via MCP)
- A reasoning loop (ReAct pattern)
- State management (LangGraph)

### 2. **Protocols Enable Ecosystems**
MCP is powerful because it's **standardized**. Any tool following MCP can work with any agent. This is how modern software scales.

### 3. **Async Is Essential for Agents**
Agents wait for tools, tools wait for APIs, APIs wait for databases. Without async, everything blocks. Learn async patterns early.

### 4. **Tool Design Matters**
Your agent is only as good as your tools. Good tools:
- Have clear names and descriptions
- Return structured data
- Handle errors gracefully
- Are atomic (do one thing well)

### 5. **Start Simple, Then Extend**
This project started with ONE tool and ONE agent. Everything else was added incrementally. Don't try to build everything at once.

---

## 🤝 Contributing

This project is designed as a learning resource. Feel free to:
- Add new MCP servers (e.g., email, Slack, Google Sheets)
- Improve error handling
- Add test coverage
- Enhance the UI
- Write tutorials

---

## 📝 License

[Add your license here]

---

## 👤 Author

**Staff Software Engineer Project**  
Built to demonstrate agentic AI patterns and MCP integration

---

## 🙏 Acknowledgments

- **Anthropic** for creating MCP
- **LangChain Team** for LangChain and LangGraph
- **Ollama** for local LLM deployment
- **Streamlit** for making Python UIs easy

---

**Remember:** The best way to learn is to build. Clone this project, break it, fix it, extend it. That's how you master agentic AI systems. 🚀
