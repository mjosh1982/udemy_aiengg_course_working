def evaluate_retrieval(results, expected_chunk_id):
    """
    Evaluate the retrieval results against the expected chunk ID.

    Args:
        results (list): A list of retrieval results, each containing a 'chunk_id'.
        expected_chunk_id (int): The expected chunk ID to compare against.

    Returns:
        bool: True if the retrieved chunk ID matches the expected chunk ID, False otherwise.
    """
    if not results:
        return False

    retrieved_ids = [result['chunk_id'] for result in results]

    return (expected_chunk_id in retrieved_ids)
