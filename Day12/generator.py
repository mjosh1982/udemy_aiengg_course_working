from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key='ollama'
)

MODEL = 'qwen3:1.7b'


def generate_answer(query, results):
    context = "\n\n".join(result["text"] for result in results)
    prompt = f"""
You are an AI assistant.
Given the user query only using the provided context. 

Rules:
- Generate a concise and informative answer.
- Do not reinvent any statements on your own. Stick to the context provided and the query from the user.
- Do not include any information that is not present in the context.
- If answer is not present then say the the information is not available.


Context: {context}
Question: {query}
"""
    response = client.completions.create(
        model=MODEL,
        message=[
            {
                "role": "system",
                "content": 'You are an AI assistant.'
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content.strip()
