import random
def process_student(student):
    if random.randint(1, 5) == 3:
        raise Exception("Primary module failed!")

    student_id = student["id"]
    marks = student["marks"]

    percentage = marks

    if percentage >= 50:
        status = "Pass"
    else:
        status = "Fail"

    result = {
        "id": student_id,
        "marks": marks,
        "percentage": percentage,
        "status": status
    }

    return result
