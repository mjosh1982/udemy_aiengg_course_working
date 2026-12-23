from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(api_key=os.getenv("API_KEY"), base_url=os.getenv("BASE_URL"))


def decompose_task(user_request):
    prompt = f'''
You are an AI task planner.
Break the user's request into smaller tasks.

CRITICAL RULE:
Return NO tasks(or "NONE") if the user request belongs to any of the below categories:
a. Greetings or casual conversation. (eg. HI, hello, how are you, good morning, good evening, good night, etc.)
b. Introductions or personal details (eg. my name is Manoj, I live in Delhi etc)
c. Memory questions about past interactions (eg. what is my name? , what did we discuss earlier? etc)
d. General Knowledge/Q&A questions that can be answered directly without tools (eg. what is Machine Learning? , what is the capital of France? , who is the president of USA? etc)

Other important rules:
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
