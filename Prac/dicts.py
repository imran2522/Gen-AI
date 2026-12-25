students = {
    "Ali": {"Math": 85, "English": 78, "Science": 92},
    "Sara": {"Math": 95, "English": 88, "Science": 90},
    "Usman": {"Math": 55, "English": 70, "Science": 65},
}
top_student = ""
highest_average = 0

for name, grades in students.items():
    marks_total = 0
    subject_count = 0

    for score in grades.values():
        marks_total += score
        subject_count += 1

    average = marks_total / subject_count
    print(f"{name}'s average: {average:.2f}")

    if top_student == "" or average > highest_average:
        highest_average = average
        top_student = name

print(f"Highest average: {top_student} ({highest_average:.2f})")
print("Students with a score below 60:")

found_low_score = False
for name, grades in students.items():
    for subject, score in grades.items():
        if score < 60:
            print(f"{name}: {subject} ({score})")
            found_low_score = True

if not found_low_score:
    print("None")