"""Recursive list flattening program."""


def flatten_list(nested_list):
    """Convert nested list into a flat list."""

    flat_list = []

    for item in nested_list:

        if isinstance(item, list):
            flat_list.extend(flatten_list(item))

        else:
            flat_list.append(item)

    return flat_list


def display_list(original_list):
    """Display original and flattened list."""

    flattened = flatten_list(original_list)

    print("Original List:")
    print(original_list)

    print("\nFlatten List:")
    print(flattened)


numbers = [10, [20, 30], [40, [50, 60]], 70, [80, [90, 100]]]

display_list(numbers)
