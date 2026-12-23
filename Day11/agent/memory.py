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


def create_database():
    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()
    cursor.execute('''
                   CREATE TABLE IF NOT EXISTS memories
                   (
                       id
                       INTEGER
                       PRIMARY
                       KEY
                       AUTOINCREMENT,
                       user_message
                       TEXT,
                       assistant_message
                       TEXT,
                       embedding
                       TEXT,
                       created_at
                       TIMESTAMP
                       DEFAULT
                       CURRENT_TIMESTAMP
                   )
                   ''')
    connection.commit()
    connection.close()


def create_embeddings(sentence):
    '''
    Function used for creating embeddings for the given sentence.
    :param sentence:
    :return:
    '''
    response = embedding_client.embeddings.create(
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


def save_memory(user_message, assistant_message):
    '''
    Function used for saving the user message and assistant message along with their embeddings in the database.
    :param user_message:
    :param assistant_message:
    :return:
    '''
    embedding = create_embeddings(user_message)
    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()
    cursor.execute('''
                   INSERT INTO memories (user_message, assistant_message, embedding)
                   VALUES (?, ?, ?)
                   ''', (user_message, assistant_message, json.dumps(embedding)))
    connection.commit()
    connection.close()


def search_semantic_memories(query, top_k=3, threshold=0.5):
    '''
    Function used for searching the semantic memories based on the query.
    :param query:
    :param top_k:
    :param threshhold:
    :return:
    '''
    query_embedding = create_embeddings(query)
    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()
    cursor.execute('SELECT user_message, assistant_message, embedding, created_at FROM memories')
    rows = cursor.fetchall()
    connection.close()

    similarities = []
    for row in rows:
        user_message, assistant_message, embedding_str, created_at = row
        embedding = json.loads(embedding_str)
        similarity = cosine_Similarity(query_embedding, embedding)
        if similarity >= threshold:
            similarities.append({
                'score': similarity,
                'user_message': user_message,
                'assistant_message': assistant_message,
                'created_at': created_at
            })

    similarities.sort(reverse=True, key=lambda x: x['score'])
    return similarities[:top_k]


def save_semantic_memory(fact):
    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()
    embedding = create_embeddings(fact)
    cursor.execute('''
                   INSERT INTO memories (user_message, assistant_message, embedding)
                   VALUES (?, ?, ?)
                   ''', (fact, "", json.dumps(embedding)))
    connection.commit()
    connection.close()
