"""Student marks processing using functional programming."""

from functools import reduce


def add_curve_marks(mark):
    """Increase marks by 5."""
    return mark + 5


def is_passing(mark):
    """Check passing marks."""
    return mark >= 50


def calculate_average(marks):
    """Calculate average marks."""
    total = reduce(lambda x, y: x + y, marks)
    return total / len(marks)


student_marks = [35, 42, 55, 60, 48, 75, 90, 25, 68, 50]


curved_marks = list(map(add_curve_marks, student_marks))

passing_marks = list(filter(is_passing, curved_marks))

average_marks = calculate_average(curved_marks)


print("Original Marks:")
print(student_marks)

print("\nMarks After +5:")
print(curved_marks)

print("\nPassing Marks:")
print(passing_marks)

print("\nAverage Marks:")
print(average_marks)
