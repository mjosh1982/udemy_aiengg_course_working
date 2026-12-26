from typing import TypedDict

from langgraph.graph import (
    StateGraph,
    START,
    END
)

from langgraph.types import (interrupt, Command)
from langgraph.checkpoint.memory import InMemorySaver

from agent.planner import planner
from agent.executor import execute_action
from agent.runner import format_answer


class AgentState(TypedDict):
    user_request: str
    current_step: int
    max_steps: int
    actions: list
    observations: list
    action: str
    finished: bool
    final_answer: str
    approval: str

def create_planner_node(tools):
    def planner_node(
            state: AgentState
    ):
        action = planner(
            state,
            tools
        )

        print("\nPlanner Selected:")
        print(action)

        return {
            "action": action,
            "finished": action == "FINISH"
        }

    return planner_node


def create_tool_node(client):
    async def tool_node(
            state: AgentState
    ):
        action = state["action"]

        observation = await execute_action(
            action,
            state,
            client
        )

        print("\nTool Observation:")
        print(observation)

        return {
            "observations": (
                    state["observations"]
                    + [
                        {
                            "step": state["current_step"],
                            "action": action,
                            "observation": observation
                        }
                    ]
            ),
            "actions": (
                    state["actions"]
                    + [action]
            ),
            "current_step": (
                    state["current_step"] + 1
            )
        }

    return tool_node


def answer_node(
        state: AgentState
):
    answer = format_answer(
        state
    )

    print("\nFinal Answer:")
    print(answer)

    return {
        "final_answer": answer,
        "finished": True
    }


def route_after_planner(
        state: AgentState
):
    if state["action"] == "FINISH":
        return "finish"

    return "approval"


def route_after_tool(
        state: AgentState
):
    if (
            state["current_step"]
            >= state["max_steps"]
    ):
        return "stop"

    return "continue"


def approval_node(
        state: AgentState
):
    decision = interrupt({
        'message': 'Approve this tool call?',
        'action': state['action']

    })

    return {'approval': decision}


def route_after_approval(
        state: AgentState
):
    if state['approval'] == 'yes':
        return 'approved'
    else:
        return 'rejected'


def build_graph(
        tools,
        client
):


    builder = StateGraph(
        AgentState
    )

    builder.add_node(
        "planner",
        create_planner_node(tools)
    )

    builder.add_node(
        "tool",
        create_tool_node(client)
    )

    builder.add_node(
        "answer",
        answer_node
    )

    builder.add_node(
        "approval",
        approval_node
    )

    builder.add_edge(
        START,
        "planner"
    )

    builder.add_conditional_edges(
        "planner",
        route_after_planner,
        {
            "approval": "approval",
            "finish": "answer"
        }
    )

    builder.add_conditional_edges(
        "tool",
        route_after_tool,
        {
            "continue": "planner",
            "stop": "answer"
        }
    )

    builder.add_conditional_edges(
        "approval",
        route_after_approval,
        {
            "approved": "tool",
            "rejected": "answer"
        }
    )

    builder.add_edge(
        "answer",
        END
    )

    checkpointer = InMemorySaver()

    return builder.compile(checkpointer=checkpointer)
