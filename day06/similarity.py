import numpy as np
from openai import OpenAI


def create_embeddings(sentence):
    '''
    Function used for creating embeddings for the given sentence.
    :param sentence:
    :return:
    '''
    response = client.embeddings.create(
        model='nomic-embed-text',
        input=sentence
    )
    embedding = response.data[0].embedding
    return embedding


def cosine_Similarity(vector1, vector2):
    '''
    Function used for calculating the cosine similarity between two vectors.
    use this after you have created embeddings for the sentences.
    :param vector1:
    :param vector2:
    :return:
    '''
    v1 = np.array(vector1)
    v2 = np.array(vector2)
    dot_product = np.dot(v1, v2) / (np.linalg.norm(v1) * np.linalg.norm(v2))
    return dot_product


# test the above functions using the below sentences
sentence1 = 'Python is programming language.'
sentence2 = 'Python is used for software development.'
sentence3 = 'Pizza is good.'

# Create a OpenAI client object to connect to the local server
client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key='ollama'
)

print(cosine_Similarity(create_embeddings(sentence1), create_embeddings(sentence2)))
print(cosine_Similarity(create_embeddings(sentence1), create_embeddings(sentence3)))
print(cosine_Similarity(create_embeddings(sentence2), create_embeddings(sentence3)))
