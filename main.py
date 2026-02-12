"""Entry point for the MCP test automation client.

Usage:
    python main.py                  # Run simple example
    python main.py --streamlit      # Run Streamlit app
    python main.py --example        # Run example script
"""

import sys
import asyncio
import subprocess


async def run_example():
    """Run the simple example."""
    from client.example import main as example_main
    await example_main()


def run_streamlit():
    """Run the Streamlit app."""
    subprocess.run(["streamlit", "run", "client/app.py"])


if __name__ == "__main__":
    if len(sys.argv) > 1:
        if sys.argv[1] == "--streamlit":
            run_streamlit()
        elif sys.argv[1] == "--example":
            asyncio.run(run_example())
        else:
            print(__doc__)
    else:
        # Default: run simple example
        asyncio.run(run_example())
