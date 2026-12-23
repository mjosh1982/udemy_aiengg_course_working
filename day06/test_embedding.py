from pprint import pprint

from openai import OpenAI
from openai.types import model

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key='ollama'
)

response = client.embeddings.create(
    model='nomic-embed-text',
    input='Python is programming language.'
)

embedding=response.data[0].embedding

print(type(embedding))
print(len(embedding))
# pprint(embedding)

response = client.embeddings.create(
    model='nomic-embed-text',
    input='Python is used for software development.'
)

embedding=response.data[0].embedding

print(type(embedding))
print(len(embedding))
# pprint(embedding)