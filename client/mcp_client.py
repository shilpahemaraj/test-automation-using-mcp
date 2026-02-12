import streamlit as st
import asyncio
import nest_asyncio
import traceback
import warnings
from contextlib import AsyncExitStack

from langchain_ollama import ChatOllama
from langgraph.prebuilt import create_react_agent
from langchain_core.messages import HumanMessage

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from langchain_mcp_adapters.tools import load_mcp_tools

# Suppress deprecation warnings for create_react_agent
warnings.filterwarnings("ignore", category=DeprecationWarning, module="langgraph")


# -------------------------------------------------
# Fix Streamlit + Async Loop Conflict
# -------------------------------------------------
nest_asyncio.apply()


# -------------------------------------------------
# MCP Server Configurations
# -------------------------------------------------

BASE_CMD = "/Users/shilpah/.local/bin/uv"

sql_server = StdioServerParameters(
    command=BASE_CMD,
    args=[
        "run", "--frozen",
        "--with", "mcp[cli]",
        "--with", "pymysql",
        "mcp", "run",
        "/Users/shilpah/Documents/projects/test-automation-using-mcp/server/mcp/sql_mcp_server.py",
    ],
)

playwright_server = StdioServerParameters(
    command=BASE_CMD,
    args=[
        "run", "--frozen",
        "--with", "mcp[cli]",
        "--with", "playwright",
        "mcp", "run",
        "/Users/shilpah/Documents/projects/test-automation-using-mcp/server/mcp/playwright_mcp_server.py",
    ],
)

excel_server = StdioServerParameters(
    command=BASE_CMD,
    args=[
        "run", "--frozen",
        "--with", "mcp[cli]",
        "--with", "openpyxl",
        "mcp", "run",
        "/Users/shilpah/Documents/projects/test-automation-using-mcp/server/mcp/excel_mcp_server.py",
    ],
)

ALL_SERVERS = [sql_server, playwright_server, excel_server]


# -------------------------------------------------
# Streamlit UI
# -------------------------------------------------

st.set_page_config(page_title="Multi-MCP Agent", layout="wide")
st.title("🧠 Multi-MCP Agent (SQL + Playwright + Excel)")

# Sidebar for model selection
with st.sidebar:
    st.header("⚙️ Settings")
    selected_model = st.selectbox(
        "Select Model",
        options=["llama3.2:1b", "qwen2.5:7b"],
        index=0,  # Default to llama3.2:1b which is available
        help="Larger models are slower but more capable"
    )
    if "model_name" not in st.session_state or st.session_state.model_name != selected_model:
        st.session_state.model_name = selected_model
    
    st.info(f"📊 Current: **{selected_model}**")
    if selected_model == "llama3.2:1b":
        st.warning("⚠️ Small model - may struggle with complex tasks")
    else:
        st.success("✓ Capable model for complex reasoning")

model = ChatOllama(
    model=st.session_state.model_name,
    base_url="http://localhost:11434",
    temperature=0,
)

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

with st.form("llm-form"):
    text = st.text_area("Ask something (SQL, Excel, Browser automation...)")
    submit = st.form_submit_button("Submit")
    new_chat = st.form_submit_button("New Chat")
    debug_info = st.checkbox("Show Debug Info")


# -------------------------------------------------
# Multi-MCP Async Agent
# -------------------------------------------------

async def generate_response_async(user_message: str, debug: bool = False):
    tools = []
    
    # Create a placeholder for logging
    log_placeholder = st.empty()
    logs = []
    
    def add_log(message):
        logs.append(f"🔹 {message}")
        log_placeholder.text_area("Agent Activity Log", "\n".join(logs), height=200)

    try:
        add_log("Starting MCP client...")
        
        async with AsyncExitStack() as stack:
            sessions = []

            # Start all MCP servers
            add_log("Connecting to MCP servers...")
            for i, server in enumerate(ALL_SERVERS):
                try:
                    server_name = ["SQL", "Playwright", "Excel"][i]
                    add_log(f"  Starting {server_name} server...")
                    read, write = await stack.enter_async_context(stdio_client(server))
                    session = await stack.enter_async_context(ClientSession(read, write))
                    await session.initialize()
                    sessions.append(session)
                    add_log(f"  ✓ {server_name} server connected")
                except Exception as e:
                    st.error(f"Failed to start MCP server: {e}")
                    raise

            # Load tools from each session
            add_log("Loading tools from MCP servers...")
            for i, session in enumerate(sessions):
                server_name = ["SQL", "Playwright", "Excel"][i]
                server_tools = await load_mcp_tools(session)
                tools.extend(server_tools)
                add_log(f"  ✓ Loaded {len(server_tools)} tools from {server_name}")

            add_log(f"Total tools available: {len(tools)}")
            add_log("Creating agent...")

            # Create LangGraph ReAct Agent
            agent = create_react_agent(model, tools)
            add_log("✓ Agent created successfully")
            
            add_log("Agent is now processing your request...")
            add_log("(This may take several minutes for complex tasks)")

            # Invoke agent with streaming for better visibility
            add_log("Starting agent execution...")
            step_count = 0
            all_chunks = []
            
            try:
                async for chunk in agent.astream(
                    {"messages": [HumanMessage(content=user_message)]}
                ):
                    # Update progress as chunks arrive
                    if chunk:
                        step_count += 1
                        all_chunks.append(chunk)
                        add_log(f"  Processing step {step_count}...")
                        
                        # Log what type of chunk we received
                        if debug:
                            chunk_keys = list(chunk.keys()) if isinstance(chunk, dict) else "non-dict"
                            add_log(f"    Chunk keys: {chunk_keys}")
            except Exception as stream_error:
                add_log(f"❌ Error during agent execution: {str(stream_error)}")
                raise
            
            if not all_chunks:
                add_log("❌ No result received from agent")
                raise Exception("Agent did not produce any output")
            
            # The last chunk should contain the final state
            result = all_chunks[-1]
            add_log("Agent execution completed!")
            
            # Extract messages from the result
            messages = []
            if isinstance(result, dict):
                # Check different possible keys where messages might be
                if "messages" in result:
                    messages = result["messages"]
                elif "agent" in result and isinstance(result["agent"], dict):
                    messages = result["agent"].get("messages", [])
                else:
                    # Try to find messages in any nested structure
                    for value in result.values():
                        if isinstance(value, dict) and "messages" in value:
                            messages = value["messages"]
                            break
            
            add_log(f"Total messages in conversation: {len(messages)}")

            if debug:
                add_log("Debug mode: Returning full result")
                return result
            
            # Extract the final answer (messages already extracted above)
            if not messages:
                add_log("❌ No messages in result")
                return "No response generated"
                
            final_message = messages[-1]
            add_log("Extracting final response...")
            
            # Show intermediate steps if available
            if len(messages) > 2:
                add_log(f"\n📝 Agent performed {len(messages) - 2} intermediate steps")
                for idx, msg in enumerate(messages[1:-1], 1):
                    msg_type = type(msg).__name__
                    add_log(f"  Step {idx}: {msg_type}")
            
            return final_message.content
    except Exception as e:
        add_log(f"❌ Error occurred: {type(e).__name__}: {str(e)}")
        st.error(f"Error in generate_response_async: {type(e).__name__}: {str(e)}")
        raise


# -------------------------------------------------
# Form Submit Handler
# -------------------------------------------------

if new_chat:
    st.session_state.chat_history = []
    st.rerun()

if submit and text:
    st.session_state.chat_history.append({"role": "user", "content": text})
    
    with st.spinner("Processing..."):
        try:
            response = asyncio.run(generate_response_async(text, debug=debug_info))
            
            if debug_info:
                st.session_state.chat_history.append({
                    "role": "assistant",
                    "content": str(response)
                })
            else:
                st.session_state.chat_history.append({
                    "role": "assistant",
                    "content": response
                })
        except Exception as e:
            error_msg = f"Error: {str(e)}\n{traceback.format_exc()}"
            st.session_state.chat_history.append({
                "role": "assistant",
                "content": error_msg
            })


# -------------------------------------------------
# Display Chat History
# -------------------------------------------------

for message in st.session_state.chat_history:
    role = message["role"]
    content = message["content"]
    
    if role == "user":
        with st.chat_message("user"):
            st.write(content)
    else:
        with st.chat_message("assistant"):
            st.write(content)
