import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from utils import (
    check_number,
    check_name,
    get_multiples_of_three
)


def test_check_number_greater_than_7():
    assert check_number(10) == "Hello"


def test_check_number_less_than_7():
    assert check_number(5) is None


def test_check_name_john():
    assert check_name("John") == "Hello, John"


def test_check_name_other():
    assert check_name("Alex") == "There is no such name"


def test_multiples_of_three():
    assert get_multiples_of_three([1, 3, 6, 7, 9]) == [3, 6, 9]