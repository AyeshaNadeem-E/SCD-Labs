def process_list(func, data):
    result = []
    for i in data:
        result.append(func(i))
    return result
def square(x):
    return x * x
def cube(x):
    return x * x * x
def double(x):
    return x * 2
def triple(x):
    return x * 3
def half(x):
    return x / 2
def add_ten(x):
    return x + 10
def subtract_five(x):
    return x - 5
def multiply_five(x):
    return x * 5
numbers = [2, 4, 6, 8, 10]
print("Original List:", numbers)
print()
print("Square:", process_list(square, numbers))
print("Cube:", process_list(cube, numbers))
print("Double:", process_list(double, numbers))
print("Triple:", process_list(triple, numbers))
print("Half:", process_list(half, numbers))
print("Add 10:", process_list(add_ten, numbers))
print("Subtract 5:", process_list(subtract_five, numbers))
print("Multiply by 5:", process_list(multiply_five, numbers))
