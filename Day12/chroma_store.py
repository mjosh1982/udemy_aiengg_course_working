import chromadb as cdb
from chromadb.config import Settings

client = cdb.PersistentClient(path='./chroma-db')

collection = client.get_or_create_collection(name='documents')


def add_chunks(chunks):
    """
    Add chunks to the ChromaDB collection.

    Args:
        chunks (list): A list of dictionaries containing chunk data.
    """
    documents = []
    embeddings = []
    ids = []
    metadata = []

    for chunk in chunks:
        documents.append(chunk['text'])
        embeddings.append(chunk['embedding'])
        ids.append(f'{chunk["source"]}_{chunk["chunk_id"]}')
        metadata.append({'source': chunk['source'],
                         'chunk_id': chunk['chunk_id']})

    collection.upsert(ids=ids,
                      documents=documents,
                      embeddings=embeddings,
                      metadatas=metadata)


def search(query_embedding, top_k=5):
    """
    Search for similar chunks in the ChromaDB collection based on the query embedding.

    Args:
        query_embedding (list): The embedding of the query.
        top_k (int): The number of top similar chunks to retrieve.

    Returns:
        list: A list of dictionaries containing the retrieved chunks and their metadata.
    """
    results = collection.query(query_embeddings=[query_embedding],
                               n_results=top_k)

    retrieved_chunks = []
    for i in range(len(results['ids'][0])):
        chunk_data = {
            'id': results['ids'][0][i],
            'text': results['documents'][0][i],
            'embedding': results['embeddings'][0][i],
            'metadata': results['metadatas'][0][i]
        }
        retrieved_chunks.append(chunk_data)

    return retrieved_chunks
