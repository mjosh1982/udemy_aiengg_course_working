import json

import numpy as np
from openai import OpenAI
from dotenv import load_dotenv
import os
import sqlite3

load_dotenv()

DATABASE = 'memory.db'

embedding_client = OpenAI(
    base_url=os.getenv('BASE_URL'),
    api_key=os.getenv("API_KEY"))


def extract_memory(user_request, assistant_message):
    prompt = f'''
You are a memory extraction system.

Read the conversation below and determine whether it contains useful long-term information about the  user.

User:
{user_request}

Assistant:
{assistant_message}

Store information only if it is useful for future interactions with the user. 
Useful information includes:
-preferences
-interest
-goals
-skills
-projects
-important user facts

DO NOT store:
-temporary questions
-current time
-random calculations
-one-time requests
-tool results
-casual conversation

If user information exists, return ONLY the fact that should be remembered.

if there is nothing useful to remember, 
return:NONE
'''

    response = embedding_client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=[
            {
                "role": "system",
                "content": "You extract useful long term memories."
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    )
    memory = response.choices[0].message.content.strip()
    return memory
