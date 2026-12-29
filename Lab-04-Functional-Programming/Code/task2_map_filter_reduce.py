from functools import reduce
marks = [35, 42, 55, 60, 48, 75, 90, 25, 68, 50]
print("Original Marks:")
print(marks)
curved_marks = list(map(lambda x: x + 5, marks))
print("\nMarks After +5:")
print(curved_marks)
passing_marks = list(filter(lambda x: x >= 50, curved_marks))
print("\nPassing Marks:")
print(passing_marks)
total = reduce(lambda x, y: x + y, curved_marks)
average = total / len(curved_marks)
print("\nAverage Marks:")
print(average)
