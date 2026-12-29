"""Higher order function implementation."""


def process_list(function, numbers):
    """Apply a function on every element of a list."""
    result = []

    for number in numbers:
        result.append(function(number))

    return result


def square(number):
    """Return square of a number."""
    return number * number


def cube(number):
    """Return cube of a number."""
    return number * number * number


def double(number):
    """Return double of a number."""
    return number * 2


def triple(number):
    """Return triple of a number."""
    return number * 3


def half(number):
    """Return half of a number."""
    return number / 2


def add_ten(number):
    """Add ten to a number."""
    return number + 10


def subtract_five(number):
    """Subtract five from a number."""
    return number - 5


def multiply_five(number):
    """Multiply number by five."""
    return number * 5


def display_results(numbers):
    """Display all mathematical operations."""
    print("Original List:", numbers)
    print("Square:", process_list(square, numbers))
    print("Cube:", process_list(cube, numbers))
    print("Double:", process_list(double, numbers))
    print("Triple:", process_list(triple, numbers))
    print("Half:", process_list(half, numbers))
    print("Add 10:", process_list(add_ten, numbers))
    print("Subtract 5:", process_list(subtract_five, numbers))
    print("Multiply by 5:", process_list(multiply_five, numbers))


numbers = [2, 4, 6, 8, 10]

display_results(numbers)
