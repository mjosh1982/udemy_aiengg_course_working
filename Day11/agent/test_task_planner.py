from task_planner import decompose_task

user_request = 'Generate a password and tell the current time and then explain python'
tasks = decompose_task(user_request)
print('------Generated Tasks------')
print(tasks)
