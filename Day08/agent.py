"""
Simple tool-using AI agent.

Flow:
    1. Connect to the MCP server and discover its tools.
    2. Ask the user for a request.
    3. Planner step: the LLM picks the single best tool for the request.
    4. Execute that tool on the MCP server.
    5. Responder step: the LLM turns the raw tool result into a natural reply.
"""

from openai import OpenAI
from dotenv import load_dotenv
import os
import asyncio

# Load BASE_URL, API_KEY and MODEL from the .env file into environment variables
load_dotenv()

# Module-level state shared across functions.
# Note: `global` has no effect at module level; these names are already global.
global tools, prompt
prompt = ''  # Last planner prompt sent to the LLM (kept for debugging)
tools = ""   # Tools discovered from the MCP server (set in main())

# OpenAI-compatible LLM client. BASE_URL lets you point at any compatible
# provider (e.g. a local server or a hosted gateway).
client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

# Helper functions that wrap the fastmcp Client (see mcp_client.py)
from mcp_client import (connect, disconnect, discover_tools, execute_tool)


def build_tool_descriptions(tools):
    """
    Build a string description of available tools for the planner prompt.
    :param tools: list of tool objects
    :return: string description of tools
    """
    tool_descriptions = ''
    for tool in tools:
        # One "Tool / Description" block per tool so the LLM can compare them
        tool_descriptions += f"""
                                Tool: {tool.name}
                                Description: {tool.description}
                                """
    return tool_descriptions


def planner(user_request, tools):
    """
    Ask the LLM to choose the best tool for the user's request.
    :param user_request: raw text typed by the user
    :param tools: list of tool objects discovered from the MCP server
    :return: name of the selected tool (whitespace stripped)
    """
    tool_descriptions = build_tool_descriptions(tools)

    # Store the prompt globally so it can be inspected after the call
    global prompt
    # Prompt forces the LLM to reply with only a tool name, so the
    # output can be passed straight to execute_tool()
    prompt = f"""
You are an AI planner.
Available tools:
{tool_descriptions}
Instructions:
1. Use the best tool based on user request
2. return only the tool name, do not return any other text
3. DO NOT explain.
user request: {user_request}
"""

    # Synchronous LLM call (blocks the event loop briefly; fine for a CLI demo)
    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=[
            {
                "role": "user",
                "content": prompt
            }])

    # The model's reply should be just the tool name
    tool_name = response.choices[0].message.content

    # print()
    # print('Planner selected:', tool_name)

    # Strip whitespace/newlines the model may add around the name
    return tool_name.strip()


async def main():
    """
    Run one request/response cycle of the agent.
    """
    # Start the MCP server and open a session to it
    mcp_client = await connect()

    # Discover the tools the server exposes
    global tools
    tools = await discover_tools(mcp_client)

    # Show the user what the agent can do
    print()
    print('---Available tools---')
    print('----------------------')
    print(build_tool_descriptions(tools))

    # Step 1: plan - let the LLM pick a tool for the user's request
    user_request = input('User:')
    tool_name = planner(user_request, tools)
    print(f"Executing tool: {tool_name}")

    # Step 2: act - run the chosen tool on the MCP server (no arguments are passed)
    tool_result = await execute_tool(mcp_client, tool_name)

    # Step 3: respond - ask the LLM to turn the raw tool result into a
    # short, natural answer to the original request
    main_prompt = f"""
        The planner responded: {tool_result}
        Generate a natural response to the user request: {user_request} using the tool result.
        Do not make the response too long. Also keep in mind that there might be special characters in the tool result
        So ensure that you separate the response from the tool result and do not include any special characters in the response.
    """
    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=[
            {
                "role": "system",
                "content": main_prompt
            }])

    # Print the final answer for the user
    print(f"{response.choices[0].message.content}")

    # Close the MCP session and stop the server process
    await disconnect(mcp_client)


if __name__ == '__main__':
    asyncio.run(main())
