from tools import get_current_time
import os
def test_get_current_time():
    current_time = get_current_time()
    print(current_time)
    assert isinstance(current_time, str)
    assert len(current_time) > 0

test_get_current_time()

def test_file_path():
    #/Users/manojjoshi/PycharmProjects/myaiagent/day05/data/python.txt
    file_name = "python_notes.txt"
    file_path = os.path.join(os.path.dirname(__file__), '../data', file_name)
    print(file_path)
    assert os.path.exists(file_path), f"File {file_name} does not exist at {file_path}"

test_file_path()