from agent.memory_extractor import extract_memory
from state import (create_state, record_observation, next_step, add_action, can_continue, finish, add_tasks,
                   add_result, complete_task, add_memory)

from task_planner import decompose_task

from memory import (save_memory, search_semantic_memories, create_database, save_semantic_memory)


def parse_decision(decision):
    '''
    Parse the decision string returned by the planner to extract the task and tool.
    :param decision: The decision string from the planner.
    :return: A tuple containing the task and tool.
    '''
    task = None
    tool = None

    for line in decision.splitlines():
        if line.startswith('TASK:'):
            task = line.split('TASK:')[1].strip()
        elif line.startswith('TOOL:'):
            tool = line.split('TOOL:')[1].strip()

    return task, tool


async def run_agent_loop(user_request, planner, execute_action, format_answer, tools, client):
    """
    Run the agent loop until the task is completed.
    :param user_request: The initial user request.
    :param planner: The planner function to choose the next action.
    :param execute_action: The function to execute the chosen action.
    :param format_answer: The function to format the final answer.
    :param tools: The tools to be used for execution.
    :param client: The client to connect to the MCP server.
    :return: The final answer after completing the task.
    """
    state = create_state(user_request)

    memories = search_semantic_memories(user_request, top_k=3)

    planned_tasks = decompose_task(user_request)

    for memory in memories:
        add_memory(state, memory)

    for task in planned_tasks:
        add_tasks(state, task)

    print('---------Task Plan---------')
    print('----------------------------')
    for item in state['tasks']:
        print('-', item['task'])

    while can_continue(state):
        print(f"\n ---Step {state['current_step'] + 1}---")

        decision = planner(state, tools)
        print(f'Planner Selected: {decision}')
        if decision == 'FINISH':
            answer = format_answer(state)
            save_memory(user_request, answer)
            fact = extract_memory(user_request, answer)
            if fact != 'NONE':
                print(f'Extracted Fact: {fact}')
                save_semantic_memory(fact)
            finish(state, answer)
            break

        # Extract task and tool
        task, tool = parse_decision(decision)

        if not task or not tool:
            add_result(state, 'Invalid planner Decision')
            next_step(state)
            continue

        state['current_task'] = task

        observation = await execute_action(tool, state, client)
        print(f'Observation: {observation}')
        add_result(state, observation)
        if not observation.lower().startswith('error'):
            complete_task(state, task)
        else:
            add_result(state, 'The previous action failed. The planner must reconsider.')
        # add_action(state, decision)
        # record_observation(state, decision, observation)
        next_step(state)

    return state
