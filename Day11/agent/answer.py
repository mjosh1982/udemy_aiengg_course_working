from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)


def format_answer(state):
    prompt = f"""
    The user asked:
    {state["user_request"]}
    
    Tasks done: 
    {state["tasks"]}
    
    Actions performed:
    {state["actions"]}
    
    Observations:
    {state["observations"]}
    
    Intermediate Results:
    {state["results"]}
    
    Relevant previous memories:
    {state["memories"]}
    
    Answer the user naturally.
    Use relevant previous memories to provide a more informed answer to the user's question.
    
    DO NOT mention:
    - planner
    - state
    - Agent loop
    - MCP
    - Internal state
    - tools
    - internal reasoning
    """

    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=[
            {
                "role": "system",
                "content": 'You are an AI assistant.'
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    )
    return response.choices[0].message.content.strip()
