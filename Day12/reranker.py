from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(
    base_url=os.getenv('BASE_URL'),
    api_key=os.getenv('API_KEY')
)

MODEL = 'qwen3:1.7b'


def rerank(query, candidates, top_k=3):
    scored = []
    for candidate in candidates:
        prompt = f"""
        You are an AI assistant. 
        Given the user query and a candidate answer, score the relevance of the candidate answer to the query on a scale from 1 to 10, where 10 is highly relevant and 1 is not relevant at all.

        User Query:
        {query}

        Document:
        {candidate['text']}
        
        Give a relevance score from 0 to 100.
        
        100 = directly answers the query
        0 = completely irrelevant

        Return ONLY the number.
        """

        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {
                    "role": "system",
                    "content": 'You are an AI reranker.'
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )
        try:
            score = float(response.choices[0].message.content.strip())
        except ValueError:
            score = 0.0  # Default to 0 if parsing fails

        scored.append({
            **candidate,
            'rerank_score': score})
    scored.sort(key=lambda x: x['rerank_score'], reverse=True)
    return scored[:top_k]
