from mcp.server.fastmcp import FastMCP
import pymysql
from pymysql import MySQLError
from typing import List, Dict

# Create an MCP server
mcp = FastMCP("sqlMCP")

# --------------------------------------------------
# MySQL configuration
# --------------------------------------------------
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "rootpassword",
    "database": "form_logic_automation",
    "cursorclass": pymysql.cursors.DictCursor,  # return rows as dicts
}

def get_db_connection():
    """
    Create and return a MySQL database connection.
    """
    return pymysql.connect(**DB_CONFIG)

# --------------------------------------------------
# Tools
# --------------------------------------------------


@mcp.tool()
def fetch_users() -> List[Dict]:
    """
    Fetch all users from the MySQL database.
    """
    try:
        conn = get_db_connection()
        with conn.cursor() as cursor:
            query = "SELECT id, username, email FROM users"
            cursor.execute(query)
            results = cursor.fetchall()
            return results

    except MySQLError as e:
        return [{"error": str(e)}]

    finally:
        if "conn" in locals():
            conn.close()


@mcp.tool()
def fetch_user_by_id(user_id: int) -> Dict:
    """
    Fetch a single user by ID from MySQL.
    """
    try:
        conn = get_db_connection()
        with conn.cursor() as cursor:
            query = "SELECT id, username FROM users WHERE id = %s"
            cursor.execute(query, (user_id,))
            result = cursor.fetchone()
            return result or {}

    except MySQLError as e:
        return {"error": str(e)}

    finally:
        if "conn" in locals():
            conn.close()


@mcp.tool()
def fetch_status_by_email(email: str) -> Dict:
    """
    Fetch a single country_status by email from MySQL.
    """
    try:
        conn = get_db_connection()
        with conn.cursor() as cursor:
            query = "SELECT status FROM country_status WHERE user_email = %s"
            cursor.execute(query, (email,))
            result = cursor.fetchone()
            return result or {}

    except MySQLError as e:
        return {"error": str(e)}

    finally:
        if "conn" in locals():
            conn.close()


# --------------------------------------------------
# Resources
# --------------------------------------------------

@mcp.resource("greeting://{name}")
def get_greeting(name: str) -> str:
    """Get a personalized greeting"""
    return f"Hello, {name}!"

# --------------------------------------------------
# Prompts
# --------------------------------------------------

@mcp.prompt()
def greet_user(name: str, style: str = "friendly") -> str:
    """Generate a greeting prompt"""
    styles = {
        "friendly": "Please write a warm, friendly greeting",
        "formal": "Please write a formal, professional greeting",
        "casual": "Please write a casual, relaxed greeting",
    }

    return f"{styles.get(style, styles['friendly'])} for someone named {name}."

# --------------------------------------------------
# Run server
# --------------------------------------------------

if __name__ == "__main__":
    mcp.run(transport='stdio')
