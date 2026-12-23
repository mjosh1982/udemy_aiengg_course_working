from pprint import pprint

from openai import OpenAI
from dotenv import load_dotenv
import os

# Load configuration from the .env file
load_dotenv()

# Initialize OpenAI client
client = OpenAI(api_key=os.getenv("API_KEY"), base_url=os.getenv("BASE_URL"))

print('=' * 40)
print(' = My AI Assistant')
print('=' * 40)
messages = []

while True:
    user_input = input("User: ")
    if user_input.lower() in ["exit", "quit", "bye", 'thanks']:
        break

    # send a question to the Ai model - this time it will use the specified base URL
    conversation = {
        "role": "user",
        "content": user_input
    }

    messages.append(conversation)

    # pprint(f'full conversation list: {messages}')

    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=messages
    )

    # Display response content
    print("AI: " + response.choices[0].message.content)

    for message in messages:
        if message['content'] == user_input:
            message['assistant'] = response.choices[0].message.content
