def flatten_list(data):
    result = []
    for item in data:
        if type(item) == list:
            result = result + flatten_list(item)
        else:
            result.append(item)
    return result
numbers = [10, [20, 30], [40, [50, 60]], 70, [80, [90, 100]]]
flat_list = flatten_list(numbers)
print("Original List:")
print(numbers)
print("\nFlatten List:")
print(flat_list)
