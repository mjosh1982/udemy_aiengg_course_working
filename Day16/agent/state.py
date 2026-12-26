from typing import TypedDict


class AgentState(TypedDict):
    '''
    This class represents the state of an agent in a task execution environment.
    It contains information about the user's request, the current step in the task execution,
    the maximum number of steps allowed, the actions taken, observations made, whether the task is finished, and the final answer produced by the agent.
    '''
    user_request: str
    current_step: int
    max_steps: int
    actions: list
    observations: list
    finished: bool
    final_answer: str
    action: str


def create_state(user_request, max_steps=5):
    """
    Create a state representation based on the user request and the maximum number of steps.

    Args:
        user_request (str): The user's request or input.
        max_steps (int): The maximum number of steps to consider for the state representation.

    Returns:
        dict: A dictionary representing the state, including the user request and the maximum number of steps.
    """
    return {
        "user_request": user_request,
        'tasks': [],
        'current_task': None,
        'current_step': 0,
        "max_steps": max_steps,
        'actions': [],
        'observations': [],
        'results': [],
        'finished': False,
        'final_answer': ''
    }


def record_observation(state, action, observation):
    """
    Record an observation in the state based on the action taken.

    Args:
        state (dict): The current state representation.
        action (str): The action taken by the agent.
        observation (str): The observation received after taking the action.
    Returns:
        dict: The updated state with the recorded observation.
    """

    state['observations'].append(
        {
            'step': state['current_step'],
            'action': action,
            'observation': observation
        }
    )


def next_step(state):
    """
    Move to the next step in the state representation.

    Args:
        state (dict): The current state representation.
    Returns:
        dict: The updated state with the current step incremented.
    """
    state['current_step'] += 1
    return state


def can_continue(state):
    '''
    This function is used to determine whether we have to continue the loop or not.
    It checks if the current step is less than the maximum steps and if the finished flag is False.
    :param state:
    :return:
    '''
    return (
            not state['finished'] and
            state['current_step'] < state['max_steps']
    )


def finish(state, final_answer):
    """
    Mark the state as finished and record the final answer.

    Args:
        state (dict): The current state representation.
        final_answer (str): The final answer to be recorded in the state.
    Returns:
        dict: The updated state with the finished flag set to True and the final answer recorded.
    """

    state['finished'] = True
    state['final_answer'] = final_answer
    return state


def add_action(state, action):
    """
    Add an action to the state representation.

    Args:
        state (dict): The current state representation.
        action (str): The action to be added to the state.
    Returns:
        dict: The updated state with the new action added.
    """
    state['actions'].append(action)
    return state


def add_tasks(state, task):
    """
    Add tasks to the state representation.

    Args:
        state (dict): The current state representation.
        task (str): The task to be added to the state.
    Returns:
        dict: The updated state with the new task added.
    """
    state['tasks'].append({
        'task': task,
        'status': 'pending'
    })
    return state


def complete_task(state, task):
    """
    Mark a task as completed in the state representation.

    Args:
        state (dict): The current state representation.
        task (str): The task to be marked as completed.
    Returns:
        dict: The updated state with the specified task marked as completed.
    """
    for item in state['tasks']:
        if item['task'] == task:
            item['status'] = 'completed'
            break
    return state


def add_result(state, result):
    """
    Add a result to the state representation.
    :param state:
    :param result:
    :return:
    """
    state['results'].append(result)
    return state


def get_pending_tasks(state):
    """
    Retrieve the list of pending tasks from the state representation.

    Args:
        state (dict): The current state representation.
    Returns:
        list: A list of pending tasks in the state.
    """
    return [item['task'] for item in state['tasks'] if item['status'] == 'pending']


def all_tasks_complete(state):
    """
    Check if all tasks in the state representation are completed.

    Args:
        state (dict): The current state representation.
    Returns:
        bool: True if all tasks are completed, False otherwise.
    """
    return all(item['status'] == 'completed' for item in state['tasks'])
