def check_number(number):
    if number > 7:
        return "Hello"
    return None


def check_name(name):
    if name == "John":
        return "Hello, John"
    return "There is no such name"


def get_multiples_of_three(numbers):
    return [num for num in numbers if num % 3 == 0]