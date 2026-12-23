from pathlib import Path

from fastmcp import Client

# Absolute path to server.py next to this file, so connect() works
# regardless of the current working directory.
SERVER_PATH = Path(__file__).resolve().parent / 'server.py'


async def connect(server):
    '''
    Connect to MCP server
    '''

    client = Client(server)
    await client.__aenter__()
    print(f'Connected to {server} Server')
    return client


async def disconnect(client):
    '''
    Disconnect from MCP server
    '''
    await client.__aexit__(None, None, None)
    print(f'Disconnected from {client} Server')


async def discover_tools(client):
    """
    Retrieve the list of tools from the MCP server.
    :param client:
    :return:
    """
    tools = await client.list_tools()
    return tools


async def execute_tool(client, tool_name, arguments=None):
    """
    Execute a specific tool on the MCP server.
    :param client:
    :param tool_name:
    :param arguments: dict of keyword arguments for the tool
    :return:
    """
    result = await client.call_tool(tool_name, arguments or {})
    return result
