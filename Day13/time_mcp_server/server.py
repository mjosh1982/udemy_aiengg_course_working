from datetime import datetime
import random
from fastmcp import FastMCP
import string
import secrets

mcp = FastMCP('Time Server')


@mcp.tool()
def get_current_time():
    """
    Returns the current time in a human-readable format.
    """
    return datetime.now().strftime("%d-%m-%Y %I:%M:%S")


@mcp.tool()
def role_dice():
    '''
    returns random number between 1 and 6
    :return:
    '''
    return random.randint(1, 6)


@mcp.tool()
def generate_password():
    """
    Generates a random password of the length 12.
    """
    length = 12

    characters = string.ascii_letters + string.digits + string.punctuation
    return ''.join(secrets.choice(characters) for _ in range(length))


if __name__ == '__main__':
    print("Starting Time MCP Server...")

    mcp.run()
