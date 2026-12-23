from chunker import create_chunks
from embeddings import (create_embedding, embed_chunks)
from chroma_store import (add_chunks, search as chroma_search)

from retriever import keyword_search
from reranker import rerank


def build_rag(test, source):
    """
    Build a RAG (Retrieval-Augmented Generation) system by creating chunks, embedding them, and adding them to the ChromaDB collection.

    Args:
        test (str): The text to be chunked and embedded.
        source (str): The source identifier for the chunks.
    """
    # Create chunks from the input text
    chunks = create_chunks(test, source)

    # Embed the chunks to get their embeddings
    embedded_chunks = embed_chunks(chunks)

    # Add the embedded chunks to the ChromaDB collection
    add_chunks(embedded_chunks)

    return embedded_chunks


def retrieve(query, top_k=5):
    """
    Retrieve relevant chunks from the ChromaDB collection based on the query.

    Args:
        query (str): The query text for retrieval.
        top_k (int): The number of top similar chunks to retrieve.

    Returns:
        list: A list of the top_k most relevant chunks.
    """
    # Create an embedding for the query
    query_embedding = create_embedding(query)

    # Search for similar chunks in the ChromaDB collection
    semantic_results = chroma_search(query_embedding, top_k=top_k)

    candidates = []

    documets = (semantic_results['documents'][0])

    metadatas = (semantic_results['metadatas'][0])

    distances = (semantic_results['distances'][0])

    for i in range(len(documets)):
        text = documets[i]
        metadata = metadatas[i]
        distance = distances[i]
        # higher score indicates more similarity, so we convert distance to similarity score
        semantic = 1 / (1 + distance)

        keyword = keyword_search(query, text)

        combined = (0.7 * semantic + 0.3 * keyword)
        candidates.append({
            'text': text,
            'source': metadata['source'],
            'chunk_id': metadata['chunk_id'],
            'semantic_score': semantic,
            'keyword_score': keyword,
            'combined_score': combined
        })

        candidates.sort(key=lambda x: x['combined_score'], reverse=True)

        candidates = candidates[:top_k]

    return rerank(query, candidates, top_k=3)
