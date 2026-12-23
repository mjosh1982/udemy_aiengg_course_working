from unittest import TestCase

from common.retriever import load_documents, retrieve


def test_load_documents():
    documents = load_documents()
    assert isinstance(documents, dict)
    assert len(documents) > 0
    for filename, content in documents.items():
        print(filename)
        print(content)
        assert isinstance(filename, str)
        assert isinstance(content, str)
        assert len(content) > 0


def test_retrieve():
    question = "MySQL"
    filename, content = retrieve(question)
    assert filename is not None
    assert content is not None
    print(f"Question: {question}")
    print(f"Retrieved from: {filename}")
    print(f"Content: {content}")


test_load_documents()
test_retrieve()
