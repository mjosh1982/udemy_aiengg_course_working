from openai import OpenAI
from dotenv import load_dotenv
import os

#Load configuration from the .env file
load_dotenv()

#Initialize OpenAI client
client = OpenAI(api_key=os.getenv("API_KEY"),base_url=os.getenv("BASE_URL"))

#send a question to the Ai model - this time it will use the specified base URL
response = client.chat.completions.create(
    model=os.getenv("MODEL"),
    messages=[
        {
            "role": "user",
            "content": "Write a poem about rain"
        }
    ]
)

#Display response content
print(response.choices[0].message.content)