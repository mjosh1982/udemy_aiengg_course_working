# import asyncico
from mcp_client import *
import asyncio


async def main():
    client = await connect()
    tools = await discover_tools(client)
    print('---Available tools---')
    for tool in tools:
        print(tool.name)
        if 'dice' in tool.name:
            result = await execute_tool(client, tool_name=tool.name)
            print(f"Result of {tool.name}: {result.content[0].text}")
    await disconnect(client)


if __name__ == '__main__':
    asyncio.run(main())
