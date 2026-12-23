from datetime import datetime

from common.tools import (generate_password, role_dice, get_current_time, read_file)


class ToolError(Exception):
    """Raised when a tool matched the input but could not produce a result."""


def execute_tool(user_input):
    if "time" in user_input.lower():
        current_time = get_current_time()
        return current_time
    elif "date" in user_input.lower():
        current_date = get_current_time()
        return current_date
    elif "password" in user_input.lower():
        password = generate_password()
        return password
    elif "dice" in user_input.lower():
        dice_roll = role_dice()
        return dice_roll
    elif 'summarize' in user_input.lower():
        # Extract the file name from the user input
        file_name = user_input.lower().split('summarize')[-1].strip()
        if not file_name:
            raise ToolError("Please provide a file name to summarize.")

        # Read the content of the specified file (read_file returns None if missing)
        content = read_file(file_name)
        if content is None:
            raise ToolError(f"File '{file_name}' not found.")
        return content
    else:
        print("No tool matched the input.")
        return None
