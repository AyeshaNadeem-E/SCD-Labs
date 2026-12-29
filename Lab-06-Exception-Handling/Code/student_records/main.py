import primary
import recovery
students = [
    {"id": 1, "marks": 80},
    {"id": 2, "marks": 45},
    {"id": 3, "marks": 70},
    {"id": 4, "marks": 30},
    {"id": 5, "marks": 90},
    {"id": 6, "marks": 55},
    {"id": 7, "marks": 40},
    {"id": 8, "marks": 65},
    {"id": 9, "marks": 75},
    {"id": 10, "marks": 20},
    {"id": 11, "marks": 85},
    {"id": 12, "marks": 60},
    {"id": 13, "marks": 50},
    {"id": 14, "marks": 35},
    {"id": 15, "marks": 95},
    {"id": 16, "marks": 25},
    {"id": 17, "marks": 88},
    {"id": 18, "marks": 42},
    {"id": 19, "marks": 68},
    {"id": 20, "marks": 77}
]
processed_records = []
checkpoint = 0
passed = 0
failed = 0
total_marks = 0
i = 0
while i < len(students):
    try:
        result = primary.process_student(students[i])
        processed_records.append(result)
        checkpoint = i + 1
        if result["status"] == "Pass":
            passed += 1
        else:
            failed += 1

        total_marks += result["marks"]

        print("Processed Student:", result["id"])

        i += 1

    except Exception as error:

        print("\nError:", error)

        i = recovery.recover(
            processed_records,
            students,
            checkpoint
        )

average = total_marks / len(processed_records)

print("\n========== FINAL RESULT ==========")

print("Total Students Processed:", len(processed_records))

print("Passed Students:", passed)

print("Failed Students:", failed)

print("Class Average:", average)


print("\nStudent Details:")

for student in processed_records:
    print(student)
