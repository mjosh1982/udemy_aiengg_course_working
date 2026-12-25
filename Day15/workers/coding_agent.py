from llm import call_llm
from logger import logger


def write_code(
    task,
    research,
    feedback=""
):

    if feedback:
        logger.info("Coding agent revising code with reviewer feedback")
    else:
        logger.info("Coding agent writing initial code")

    prompt = f"""
You are a Coding Agent.

Write or revise Python code based on
the task and research.

Task:
{task}

Research:
{research}

Previous Reviewer Feedback:
{feedback}

If reviewer feedback is provided,
correct the identified problems.

Return:

1. Short explanation
2. Complete Python code
"""

    response = call_llm(
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    logger.info("Coding agent finished")

    return response
