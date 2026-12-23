from mcp_client import (connect, disconnect, discover_tools, execute_tool)


async def create_tool_registry(servers):
    """
    Create a registry of tools from multiple MCP servers.
    :param servers: List of server paths
    :return: Dictionary with server paths as keys and their tools as values
    """
    clients = []
    tool_registry = {}

    for server in servers:
        client = await connect(server)
        clients.append(client)
        tools = await discover_tools(client)
        for tool in tools:
            tool_registry[tool.name] = {
                'client': client,
                'tool': tool
            }

    return clients, tool_registry


async def close_server(clients):
    """
    Close connections to all MCP servers.
    :param clients: List of connected clients
    """
    for client in clients:
        await disconnect(client)


async def run_tool(tool_registry, tool_name, arguments=None):
    """
    Execute a specific tool from the registry.
    :param tool_registry: Dictionary of tools
    :param tool_name: Name of the tool to execute
    :param arguments: Dictionary of arguments for the tool
    :return: Result of the tool execution
    """
    if tool_name not in tool_registry:
        raise ValueError(f"Tool '{tool_name}' not found in the registry.")

    client = tool_registry[tool_name]['client']
    result = await execute_tool(client, tool_name, arguments)
    return result

async def close_servers(clients):
    for client in clients:
        await disconnect(client)
