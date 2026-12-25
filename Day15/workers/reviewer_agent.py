import json
import re

from llm import call_llm
from logger import logger


def _extract_json(text):
    # Drop <think>...</think> blocks and ```json fences some models emit.
    text = re.sub(r"<think>.*?</think>", "", text, flags=re.DOTALL)
    text = re.sub(r"```(?:json)?", "", text)

    start = text.find("{")
    end = text.rfind("}")

    if start == -1 or end == -1:
        raise ValueError("No JSON object found in reviewer response.")

    return json.loads(text[start:end + 1])


def review(
    task,
    code
):

    logger.info("Reviewer agent started")

    prompt = f"""
You are a Reviewer Agent.

Review the following Python solution.

Task:
{task}

Solution:
{code}

Check:

1. Correctness
2. Python syntax
3. Logic
4. Missing issues
5. Possible improvements

Return ONLY valid JSON.

Use exactly this format:

{{
    "status": "approved",
    "feedback": "The solution is correct."
}}

OR:

{{
    "status": "needs_revision",
    "feedback": "Explain what needs to be changed."
}}

Use "approved" only when the solution
is acceptable.

Use "needs_revision" when the solution
requires a correction.
"""

    response = call_llm(
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    try:
        result = _extract_json(response)
    except ValueError as e:
        # json.JSONDecodeError is a subclass of ValueError
        logger.error(f"Reviewer returned invalid JSON: {e}")
        raise

    logger.info(f"Reviewer status: {result.get('status')}")

    return result
