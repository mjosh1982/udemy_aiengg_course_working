from common.tools import (
    get_current_time,
    generate_password,
    role_dice)


def test_get_current_time():
    '''
    test case to test scenarios related to get_current_time
    :return:
    '''
    current_time = get_current_time()
    print(current_time)
    assert isinstance(current_time, str)
    assert len(current_time) > 0


def test_generate_password():
    '''
    test case to test scenarios related to generate_password
    :return:
    '''
    test_password = generate_password()
    print(test_password)
    assert len(test_password) == 12


def test_role_dice():
    '''
    test case to test scenarios related to role_dice
    :return:
    '''
    val = role_dice()
    print(val)
    assert isinstance(val, int)
    assert val > 0


test_get_current_time()
test_generate_password()
test_role_dice()
