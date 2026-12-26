from langgraph.graph import (StateGraph, START, END)
from planner import planner
from state import AgentState
from executor import execute_action
from runner import format_answer_runner


def create_planner_node(tools):
    """
    Create a planner node in the state graph.

    Args:
        tools (list): A list of available tools for planning.
    Returns:
        tuple: A tuple containing the planner node and its connections.
    """

    def planner_node(state: AgentState):
        """
        The planner node function that decides the next action based on the current state.

        Args:
            state (AgentState): The current state of the agent.
        Returns:
            str: The decision made by the planner.
        """
        print("\n---Planner Node---")
        action = planner(state, tools)
        print('Planner Selected:', action)

        return {
            'actions': state['actions'],
            'action': action,
            'observations': state['observations'],
            'current_step': state['current_step'],
            'finished': action == 'FINISH',
            'final_answer': state['final_answer']
        }

    return planner_node


def create_tool_node(client):
    """
    Create a tool node for the graph.
    :param client: MCP client
    :return: tool node function
    """

    async def tool_node(state: AgentState):
        action = state['action']
        if not action:
            raise ValueError("No action specified in state.")

        observation = await execute_action(action, state, client)

        return {
            'observations': (
                    state['observations']
                    + [
                        {
                            'step': state['current_step'],
                            'action': action,
                            'observation': observation
                        }
                    ]
            ),
            'actions': (
                    state['actions'] + [action]
            ),
            'current_step': state['current_step'] + 1
        }

    return tool_node


def route_after_planner(state: AgentState):
    """
    Route the state after the planner node based on the decision made.

    Args:
        state (AgentState): The current state of the agent.
    Returns:
        str: The next node to route to in the state graph.
    """
    if state['action'] == 'FINISH':
        return 'finish'
    else:
        return 'tool'


def route_after_tool(state: AgentState):
    """
    Route the state after the tool node based on the current step and maximum steps.

    Args:
        state (AgentState): The current state of the agent.
    Returns:
        str: The next node to route to in the state graph.
    """
    if state['current_step'] >= state['max_steps']:
        return 'stop'
    else:
        return 'continue'


def answer_node(state: AgentState):
    """
    Node to format the final answer based on the current state.

    Args:
        state (AgentState): The current state of the agent.
    Returns:
        dict: The updated state with the final answer.
    """
    final_answer = format_answer_runner(state)
    return {
        'final_answer': final_answer,
        'finished': True
    }


def build_graph(tools, client):
    """
    Build the state graph for the agent.

    Args:
        tools (list): A list of available tools for planning.
    Returns:
        StateGraph: The constructed state graph.
    """
    builder = StateGraph(AgentState)

    # Create the planner node with the provided tools
    planner_node = create_planner_node(tools)
    tool_node = create_tool_node(client)

    # Add nodes to the graph
    builder.add_node('planner', planner_node)
    builder.add_node('tool', tool_node)
    builder.add_node('answer', answer_node)
    builder.add_edge(START, 'planner')
    builder.add_conditional_edges('planner', route_after_planner, {'tool': 'tool', 'finish': 'answer'})
    builder.add_conditional_edges('tool', route_after_tool, {'continue': 'planner', 'stop': 'answer'})
    builder.add_edge('answer', END)
    return builder.compile()
