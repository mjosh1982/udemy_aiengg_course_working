from mcp_manager import execute_tool


async def execute_action(action, state, tool_registry):
    tool_name = action['tool']
    arguments = action.get('arguments', {})
    
    result = await execute_tool(
        tool_registry,
        tool_name,
        arguments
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
