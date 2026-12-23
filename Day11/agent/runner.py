from openai import OpenAI
from dotenv import load_dotenv
import os
import asyncio
from Day08.mcp_client import (
    connect,
    disconnect,
    discover_tools
)
from memory import create_database
from planner import planner
from executor import execute_action
from loop import run_agent_loop
from answer import format_answer

load_dotenv()

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)


# def format_answer_runner(state):
#     prompt = f"""
#     The user asked:
#     {state["user_request"]}
#     Actions performed:
#     {state["actions"]}
#     Observations:
#     {state["observations"]}
#
#     Answer the user naturally.
#
#     Do not mention internal planning. Do not mention state. Do not mention tools.
#
#     """
#
#     response = client.chat.completions.create(
#         model=os.getenv("MODEL"),
#         messages=[
#             {
#                 "role": "user",
#                 "content": prompt
#             }
#         ]
#     )
#     return response.choices[0].message.content.strip()


async def main():
    create_database()
    client = await connect()
    tools = await discover_tools(client)
    print()
    print("Available Tools")
    print("----------------")
    for tool in tools:
        print(tool.name)

    user_request = input("\nUser:")

    state = await run_agent_loop(
        user_request,
        planner,
        execute_action,
        format_answer,
        tools,
        client
    )

    print()
    print("Final Answer:")
    print(state["final_answer"])

    await disconnect(client)


if __name__ == "__main__":
    asyncio.run(main())
