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


def create_embedding(text):
    response = client.embeddings.create(
        model='nomic-embed-text',
        input=text
    )
    embedding = response.data[0].embedding
    return embedding


def embed_chunks(chunks):
    embeddings = []
    for chunk in chunks:
        embedding = create_embedding(chunk['text'])
        embeddings.append({
            'text': chunk['text'],
            'source': chunk['source'],
            'embedding': embedding,
            'chunk_id': chunk['chunk_id']
        })
    return embeddings
