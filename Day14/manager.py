from openai import OpenAI
from dotenv import load_dotenv
import os
from research_agent import research
from coding_agent import write_code
from reviewer_agent import review
from state import create_state

load_dotenv()
client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

MAX_REVISIONS = 3


def choose_worker(state):
    prompt = f"""You are the Manager Agent.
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
    
    Revision Count:
    {state["revision_count"]}
    
    Maximum Revisions:
    {MAX_REVISIONS}
    
    History:
    {state["history"]}
    Available workers:
    research
    coding
    review
    
    Rules:
    1. Choose research if research is needed and has not been completed.
    2. Choose coding if research is available and code is not available.
    3. If review.status is "needs_revision", choose coding so the code can be revised. If review.status is "approved", choose finish.
    4. If code exists and there is no review, choose review.
    5. If the previous review requested revision and new code has been generated, choose review again.
    6. If the latest review status is "approved", choose finish.
    7. If the maximum revision count has been reached, choose finish.
    
    Return ONLY one of these words:
    research
    coding
    review
    finish
    """

    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )
    # Normalise replies like "Research." or "**coding**" to a bare word
    return (response.choices[0]
            .message.content.strip().lower().strip(".*`'\" \n"))


def run_manager(task):
    # print(("\n Manager -> Research Agent"))
    #
    # research_result = research(task)
    #
    # print(("\n Manager -> Coding Agent"))
    #
    # code_result = write_code(task, research_result)
    #
    # print(("\n Manager -> Reviewer Agent"))
    #
    # review_result = review(task, code_result)
    #
    # return {
    #     "research_result": research_result,
    #     "code_result": code_result,
    #     "review_result": review_result
    # }
    state = create_state(task)

    while True:
        worker = choose_worker(state)

        print(f"\n Manager selected -> {worker.capitalize()} Agent")

        if worker == "research":
            state["research"] = research(
                state["task"]
            )
            state["history"].append(
                "research"
            )
        elif worker == "coding":
            if state["review"] and state['revision_count'] >= MAX_REVISIONS:
                print('Maximum revisions reached.')
                break
            feedback = ""
            if state["review"]:
                feedback = state["review"].get("feedback", "")
                state["revision_count"] += 1
            state["code"] = write_code(state["task"], state["research"], feedback)
            state["history"].append("coding")
        elif worker == "review":
            state["review"] = review(
                state["task"],
                state["code"]
            )
            state["history"].append(
                "review"
            )
        elif worker == "finish":
            print("\n Manager -> FINISH")
            break
        else:
            raise ValueError(f"Unknown worker: {worker}")
    return state
