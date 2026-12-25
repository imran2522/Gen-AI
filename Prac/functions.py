def calculate_grade(marks):
    if marks < 0 or marks > 100:
        return "Invalid marks"
    if marks >= 90:
        return "A+"
    if marks >= 80:
        return "A"
    if marks >= 70:
        return "B"
    if marks >= 60:
        return "C"
    if marks >= 50:
        return "D"
    return "Fail"


def report(students):
    passed = 0

    for name in students:
        marks = students[name]
        grade = calculate_grade(marks)
        print(f"{name}: {marks} marks, Grade {grade}")
        if marks >= 50 and marks <= 100:
            passed += 1

    print("Students who passed:", passed)


students = {
    "Ali": 85,
    "Sara": 92,
    "Usman": 45,
    "Ayesha": 50,
}
report(students)