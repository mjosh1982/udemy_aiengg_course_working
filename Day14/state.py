def create_state(task):
    return {
        'task': task,
        'research': "",
        'code': "",
        'review': {
            "reviewer": "pending",
            'comments': [],
        },
        'history': [],
        'revisoin_count': 0,
    }
