import numpy as np
from embeddings import create_embedding, embed_chunks


def cosine_similarity(vector1, vector2):
    '''
    Function used for calculating the cosine similarity between two vectors.
    :param vector1:
    :param vector2:
    :return:
    '''
    v1 = np.array(vector1)
    v2 = np.array(vector2)

    return np.dot(v1, v2) / (
            np.linalg.norm(v1) *
            np.linalg.norm(v2)
    )


def semantic_search(query, chunks, top_k=5):
    '''
    Function used for searching the semantic memories based on the query.
    :param query:
    :param chunks:
    :param top_k:
    :return:
    '''
    query_embedding = create_embedding(query)
    results = []
    for chunk in chunks:
        # chunk_embedding = embed_chunks(chunk)
        similarity_score = cosine_similarity(query_embedding, chunk['embedding'])
        results.append({
            'text': chunk['text'],
            'semantic_score': similarity_score,
            'chunk_id': chunk['chunk_id'],
            'source': chunk['source']
        })

    results.sort(key=lambda x: x['semantic_score'], reverse=True)
    # relevant_chunks = [chunk for chunk in results if chunk['score'] >= top_k]

    return results[:top_k]


def keyword_search(query, text):
    '''
    Function used for searching the text based on the keyword query.
    :param query:
    :param text:
    :return:
    '''
    query_words = set(query.lower().split())
    text_words = set(text.lower().split())
    if not query_words:
        return 0.0

    matches = (query_words & text_words)

    return len(matches) / len(query_words)


def hybrid_search(query, chunks, top_k=5, semantic_weight=0.7, keyword_weight=0.3):
    '''
    Function used for performing a hybrid search using both semantic and keyword search.
    :param query:
    :param chunks:
    :param top_k:
    :param semantic_weight:
    :param keyword_weight:
    :return:
    '''
    query_embedding = create_embedding(query)
    results = []
    for chunk in chunks:
        semantic_score = cosine_similarity(query_embedding, chunk['embedding'])
        keyword_score = keyword_search(query, chunk['text'])
        combined_score = (semantic_weight * semantic_score) + (keyword_weight * keyword_score)
        results.append({
            'text': chunk['text'],
            'semantic_score': semantic_score,
            'keyword_score': keyword_score,
            'combined_score': combined_score,
            'chunk_id': chunk['chunk_id'],
            'source': chunk['source']
        })

    results.sort(key=lambda x: x['combined_score'], reverse=True)

    return results[:top_k]
