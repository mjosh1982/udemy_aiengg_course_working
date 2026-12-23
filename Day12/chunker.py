def create_chunks(text, source, chunk_size=200, overlap=200):
    """
    Function to create chunks of text with a specified size and overlap.
    :param text: The input text to be chunked.
    :param source: The source of the text (e.g., filename or URL).
    :param chunk_size: The maximum size of each chunk.
    :param overlap: The number of characters to overlap between chunks.
    :return: A list of dictionaries containing the chunks and their metadata.
    """

    words = text.split()
    chunks = []
    start = 0
    chunk_id = 0
    while start < len(words):
        end = start + chunk_size
        chunk_text = ' '.join(words[start:end])
        chunk_metadata = {
            'source': source,
            'text': chunk_text,
            'chunk_id': chunk_id
        }
        chunks.append(chunk_metadata)
        start += chunk_size - overlap
        chunk_id += 1
    return chunks
