import asyncio
import concurrent.futures

from crewai.tools import tool

from mcp_client import (
    connect,
    execute_tool,
    disconnect
)


async def call_mcp_current_time():

    client = await connect()

    try:

        result = await execute_tool(
            client,
            "current_time"
        )

        return result.content[0].text

    finally:

        await disconnect(client)


def _run_in_new_loop(coro):
    """Run a coroutine in a fresh event loop on a background thread."""
    with concurrent.futures.ThreadPoolExecutor(max_workers=1) as executor:
        future = executor.submit(asyncio.run, coro)
        return future.result()


@tool("MCP Current Time")
def mcp_current_time() -> str:
    """Get the current date and time from MCP."""

    return _run_in_new_loop(call_mcp_current_time())

