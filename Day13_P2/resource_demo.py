import asyncio
from pathlib import Path

from fastmcp import Client

SERVER_PATH = Path(__file__).resolve().parent / 'weather-mcp-server' / 'server.py'


async def main():
    async with Client(str(SERVER_PATH)) as client:
        resources = await client.list_resources()
        print("Available Resources")
        print('-------------------')

        for resource in resources:
            print(f"Resource Name: {resource.name}")
            print(f"Resource Description: {resource.description}")
            print(f"Resource MIME Type: {resource.mime_type}")
            print(f"Resource URI: {resource.uri}")
            print('-------------------')

        result = await client.read_resource('weather://cities')

        print('Resource Content')
        print('-------------------')
        print(result[0].text)

        await client.__aexit__(None, None, None)


if __name__ == '__main__':
    asyncio.run(main())
