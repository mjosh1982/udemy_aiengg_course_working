from openai import OpenAI
from dotenv import load_dotenv
import os
from common.retriever import load_documents

load_dotenv()

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)


def choose_tool(user_request):
    planner_prompt = f'''
You are an AI planner.
Available tools 
1. get_current_time
Use when the use asks for the current date and time.
2. get_weather
Use when the user asks for the current weather.
3. role_dice
Use when the user asks to roll a dice.
4. read_file
Use when the user asks to read a file.
5. generate_password
Use when the user asks to generate a password.
You are given a user request: {user_request}
You need to choose the most appropriate tool based on the user request and from the available tools just return the only tool name.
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
                "content": planner_prompt
            }])

    return response.choices[0].message.content.strip()
