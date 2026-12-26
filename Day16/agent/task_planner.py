from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(api_key=os.getenv("API_KEY"), base_url=os.getenv("BASE_URL"))


def decompose_task(user_request):
    prompt = f'''
You are an AI task planner.
Break the user's request into smaller tasks.

Rules:
1. Break the request into smaller tasks.
2. Create only the tasks necessary to complete the request.
3. Each task should be a short action.
4. Return one task per line.
5. Do not number the tasks.
6. Do not explain the anything.

User Request:
{user_request}
'''
    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=[
            {
                "role": "system",
                "content": "You are an AI assistant."
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    )
    tasks = []
    result = response.choices[0].message.content.strip()
    for line in result.splitlines():
        tasks.append(line)
    return tasks
