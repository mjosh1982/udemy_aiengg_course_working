from agent.state import create_state
from config import MAX_REVISIONS
from llm import call_llm
from logger import logger
from validation import validate_task
from workers.coding_agent import write_code
from workers.research_agent import research
from workers.reviewer_agent import review


def choose_worker(state):

    prompt = f"""
You are the Manager Agent.

Your job is to decide which worker
should act NEXT.

Original Task:
{state["task"]}

Research:
{state["research"]}

Code:
{state["code"]}

Review:
{state["review"]}

History:
{state["history"]}

Revision Count:
{state["revision_count"]}

Maximum Revisions:
{MAX_REVISIONS}

Available workers:

research
coding
review
finish

Decision rules:

- If Research is empty, choose research.

- If Research exists and Code is empty, choose coding.

- If a Review exists with status
  "needs_revision" and the Revision count is below the maximum, choose coding.

- If Code exists and there is no Review, choose review.

- If the previous review requested
  revision and new code has been generated,  choose review again.

- If the latest Review status is
  "approved", choose finish.

- If the maximum revision count has
  been reached, choose finish.

Return ONLY one word:

research
coding
review
finish
"""
    response = call_llm(
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.strip().lower()


def run_manager(task):
    task = validate_task(task)
    state = create_state(
        task
    )
    logger.info(f"Starting manager for task: {task}")

    while True:

        worker = choose_worker(
            state
        )
        logger.info(f"Manager selected: {worker}")

        if worker == "research":

            state["research"] = research(
                state["task"]
            )

            state["history"].append(
                "research"
            )

        elif worker == "coding":

            if (
            state["review"]
            and state["revision_count"]
            >= MAX_REVISIONS
            ):

                logger.warning(
                    f"Maximum revisions reached: {MAX_REVISIONS}"
                )

                break

            feedback = ""

            if state["review"]:

                feedback = state[
                "review"
                ].get(
                "feedback",
                ""
                )

            state["revision_count"] += 1

            state["code"] = write_code(
            state["task"],
            state["research"],
            feedback
            )

            state["review"] = ""

            state["history"].append(
            "coding"
            )

        elif worker == "review":

            state["review"] = review(
                state["task"],
                state["code"]
            )

            state["history"].append(
                "review"
            )

        elif worker == "finish":
            logger.info("Manager finished the workflow.")

            break

        else:

            logger.error(f"Unknown worker: {worker}")

            raise ValueError(
                f"Unknown worker: {worker}"
            )

    return state
