import asyncio
from pathlib import Path

from mcp_manager import (
    create_tool_registry,
    close_servers,
    run_tool
)


async def main():

    base_dir = Path(__file__).resolve().parent

    servers = [
        str(base_dir / "time_mcp_server" / "server.py"),
        str(base_dir / "weather_mcp_server" / "weather_mcp_server.py")
    ]

    clients, tool_registry = (
        await create_tool_registry(
            servers
        )
    )

    try:

        print("\nAvailable Tools")
        print("----------------")

        for tool_name in tool_registry:
            print(tool_name)

        calls = [
            ("get_weather", {"city": "Delhi"}),
            ("get_current_time", None),
        ]

        print("\nTool Results")
        print("----------------")

        for tool_name, args in calls:
            result = await run_tool(tool_registry, tool_name, args)
            text = result.content[0].text if result.content else result
            print(f"{tool_name}: {text}")

    finally:
        await close_servers(
            clients
        )


if __name__ == "__main__":
    asyncio.run(main())

