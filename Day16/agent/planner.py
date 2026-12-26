from openai import OpenAI
from dotenv import load_dotenv
import os

from Day16.agent.state import AgentState

load_dotenv()

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)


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


def planner(state, tools):
    tool_descriptions = build_tool_descriptions(tools)
    prompt = f'''
        You are an AI Planner.

        Your job is to decide ONLY the next action.
        
        User Request:
        {state["user_request"]}
        
        Completed Actions:
        {state["actions"]}
        
        Previous Observations:
        {state["observations"]}
        
        Available Tools:
        {tool_descriptions}
        
        Rules:
        
        1. Choose only ONE next action.
        2. Never repeat an action that has already been completed.
        3. Use the observations to decide what is still required.
        4. If the user's request has been completely satisfied, return FINISH.
        5. Return ONLY the tool name or FINISH.
        6. Do not explain your answer.
        
        Next Action:
        '''

    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=[
            {
                "role": "system",
                "content": 'You are an AI planner.'
            },
            {
                "role": "user",
                "content": prompt
            }])

    return response.choices[0].message.content.strip()


def create_planner_node(tools):
    """
    Create a planner node that can be used in the agent loop.
    :param tools: list of tool objects
    :return: planner function
    """

    def planner_node(state: AgentState):
        action = planner(state, tools)

        print(f'Planner Selected: {action}')
        return {
            'action': action,
            'finished': action == 'FINISH'
        }

    return planner_node
