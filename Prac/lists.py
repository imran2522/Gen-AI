students = [["Ali", 85], ["Sara", 92], ["Usman", 78], ["Ayesha", 95]]
topper = students[0]
marks_total = 0
student_count = 0

for student in students:
    print(f"{student[0]}: {student[1]}")
    marks_total += student[1]
    student_count += 1
    if student[1] > topper[1]:
        topper = student

class_average = marks_total / student_count
print(f"Topper: {topper[0]} ({topper[1]}), Class average: {class_average}")