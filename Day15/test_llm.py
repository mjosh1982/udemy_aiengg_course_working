from llm import call_llm
from logger import logger

messages = [
    {
        "role": "user",
        "content": "Explain in one sentence what an AI agent is."
    }
]

try:
    result = call_llm(messages)
    print(result)
except RuntimeError as e:
    logger.error(f"Agent could not contact the LLM: {e}")
