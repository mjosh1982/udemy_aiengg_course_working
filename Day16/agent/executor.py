from Day08.mcp_client import (execute_tool, discover_tools, connect, disconnect)
from Day16.agent.state import AgentState





async def execute_action(action, state, client):
    result = await execute_tool(
        client,
        action
    )
    if hasattr(result, "content"):
        '''
        This asks: Does the result object have a
        content attribute? ###
        MCP tool results commonly contain their
        actual output inside content.
        '''
        if result.content:
            return result.content[0].text

    return str(result)
