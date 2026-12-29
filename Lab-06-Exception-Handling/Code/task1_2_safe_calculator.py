import math
def safe_integer_input(message):
    attempts = 3
    while attempts > 0:
        try:
            number = int(input(message))
            if number < 0:
                raise ValueError("Negative numbers are not allowed")
            return number
        except ValueError as e:
            print("Error:", e)
            attempts = attempts - 1
            print("Attempts left:", attempts)
    print("Too many wrong attempts!")
    return None
def safe_add(a, b):
    try:
        return a + b
    except TypeError:
        return "Error: Invalid data type"
def safe_subtract(a, b):
    try:
        return a - b
    except TypeError:
        return "Error: Invalid data type"
def safe_multiply(a, b):
    try:
        return a * b
    except TypeError:
        return "Error: Invalid data type"
def safe_divide(a, b):
    try:
        if b == 0:
            return "Error: Cannot divide by zero"
        return a / b
    except TypeError:
        return "Error: Invalid data type"
def safe_power(a, b):
    try:
        return a ** b
    except OverflowError:
        return "Error: Number too large"

    except TypeError:
        return "Error: Invalid data type"
def safe_modulus(a, b):
    try:
        if b == 0:
            return "Error: Cannot divide by zero"
        return a % b
    except TypeError:
        return "Error: Invalid data type"
def safe_sqrt(a):
    try:
        if a < 0:
            return "Error: Cannot take square root of negative number"
        return math.sqrt(a)
    except TypeError:
        return "Error: Invalid data type"
def safe_floor(a):
    try:
        return math.floor(a)
    except TypeError:
        return "Error: Invalid data type"
def safe_ceil(a):
    try:
        return math.ceil(a)
    except TypeError:
        return "Error: Invalid data type"
def safe_absolute(a):
    try:
        return abs(a)
    except TypeError:
        return "Error: Invalid data type"
print("------ Safe Calculator ------")
num1 = safe_integer_input("Enter first number: ")
if num1 is not None:
    num2 = safe_integer_input("Enter second number: ")
    if num2 is not None:
        print("\nResults:")
        print("Addition:", safe_add(num1, num2))
        print("Subtraction:", safe_subtract(num1, num2))
        print("Multiplication:", safe_multiply(num1, num2))
        print("Division:", safe_divide(num1, num2))
        print("Power:", safe_power(num1, num2))
        print("Modulus:", safe_modulus(num1, num2))
        print("Square Root of first number:", safe_sqrt(num1))
        print("Floor:", safe_floor(num1))
        print("Ceil:", safe_ceil(num1))
        print("Absolute:", safe_absolute(num1))
