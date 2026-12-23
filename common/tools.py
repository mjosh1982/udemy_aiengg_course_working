import os
from datetime import datetime
import random
import string
import secrets


def get_current_time():
    """
    Returns the current time in a human-readable format.
    """
    return datetime.now().strftime("%d-%m-%Y %I:%M:%S")


def generate_password():
    """
    Generates a random password of the length 12.
    """
    length = 12

    characters = string.ascii_letters + string.digits + string.punctuation
    return ''.join(secrets.choice(characters) for _ in range(length))


def role_dice():
    '''
    returns random number between 1 and 6
    :return:
    '''
    return random.randint(1, 6)


def read_file(file_name):
    """
    Reads the content of a file and returns it as a string.
    """
    try:
        file_path = os.path.join(os.path.dirname(__file__), 'data', file_name)
        with open(file_path, 'r') as file:
            return file.read()
    except FileNotFoundError:
        print(f"File not found: {file_name}")
        return None
