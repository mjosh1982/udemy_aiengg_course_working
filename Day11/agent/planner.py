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
        
        Relevant Previous Memories:
        {state['memories']}
        
        
        Rules:
        1. If the request can be answered directly using conversational memory, standard knowledge, or if the task list is empty/NONE, respond ONLY with: FINISH
        2. If a tool is required to complete a pending task, respond strictly in this format:
        TASK:<task description>
        TOOL:<exact tool name from available tools>
        3. NEVER output "TOOL:none" or invent tool name. If no valid tool from available tools then just return FINISH.
        4. Choose only ONE pending task.
        5. Select the best available tool for that task.
        6. Do not select a completed task.
        7. Use previous observations and relevant memories.
        8. If an action failed, reconsider the plan.
        9. If all tasks are completed, return FINISH.
        10. Return exactly:
        TASK:<task>
        TOOL: <tool>
        11. Do not explain your answer.
        
        Next Decision:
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
