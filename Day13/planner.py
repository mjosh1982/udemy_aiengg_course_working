from openai import OpenAI
from dotenv import load_dotenv
import os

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
                                Input Schema: {tool.input_schema}
                                """
    return tool_descriptions


def planner(state, tools):
    tool_descriptions = build_tool_descriptions(tools)
    prompt = f'''
        You are an AI planner.
        
        your job is to decide the next action.
        
        User Request:
        {state["user_request"]}
        
        Tasks:
        {state["tasks"]}
        
        Completed Actions:
        {state["actions"]}
        
        Previous Observations:
        {state["observations"]}
        
        Intermediate State:
        {state['results']}
        
        Available tools:
        {tool_descriptions}
        
        
        Rules:
        
        1. Choose only ONE pending task.
        2. Select the best available tool for that task.
        3. Do not select a completed task.
        4. Use previous observations and results.
        5. If an action failed, reconsider the plan.
        6. If all tasks are completed, return FINISH.
        7. Return exactly:
        {{
        "tool": "<tool>",
        "arguments": {{
            "argument_name": "argument_value"
        }}
        
        }}
        8. For FINISH return exactly:
        {{
            "tool": "FINISH",
            "arguments": {{}}
        }}
        9. Do not explain your answer.
        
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
