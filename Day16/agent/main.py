import asyncio

from Day08.mcp_client import (
    connect,
    disconnect,
    discover_tools
)
from graph import build_graph


async def main():
    client = await connect()

    tools = await discover_tools(client)

    print('Available Tools')
    print('-' * 20)

    for tool in tools:
        print(tool.name)

    graph = build_graph(tools, client)

    user_request = input('\n User:')

    initial_state = {
        "user_request": user_request,
        "current_step": 0,
        "max_steps": 5,
        "actions": [],
        "observations": [],
        "finished": False,
        "final_answer": "",
        'action': ''
    }

    result = await graph.ainvoke(initial_state)

    print("\nFinal State")
    print("-----------")
    print(result["final_answer"])
    await disconnect(client)


if __name__ == "__main__":
    asyncio.run(main())
