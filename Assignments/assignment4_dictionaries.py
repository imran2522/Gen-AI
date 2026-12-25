# 1. Student profile
student = {
    "name": "Ali",
    "age": 22,
    "city": "Lahore",
    "course": "Computer Science",
}

for key in student.keys():
    print(f"{key}: {student[key]}")

student["city"] = "Karachi"
student["batch"] = "2026"
print(f"Updated profile: {student}")


# 2. Safe access
person = {"name": "Ali", "age": 22}
print(person.get("email", "Not available"))


# 3. Loop through items
prices = {"apple": 250, "banana": 120, "mango": 300}

for fruit, price in prices.items():
    print(f"{fruit}: Rs. {price}")


# 4. Total bill
cart = {"apple": 2, "mango": 3}
total = 0

for item, quantity in cart.items():
    total += prices[item] * quantity

print(f"Total: Rs. {total}")


# 5. Word frequency
sentence = input("Enter a sentence: ")
word_counts = {}

for word in sentence.split():
    if word in word_counts:
        word_counts[word] += 1
    else:
        word_counts[word] = 1

print(word_counts)


# 6. Phone book
phone_book = {}
choice = ""

while choice != "5":
    print("\nPhone book")
    print("1. Add contact")
    print("2. Search contact")
    print("3. Delete contact")
    print("4. Show all")
    print("5. Exit")
    choice = input("Choose an option: ")

    if choice == "1":
        name = input("Enter contact name: ")
        phone_number = input("Enter phone number: ")
        phone_book[name] = phone_number
        print("Contact saved.")
    elif choice == "2":
        name = input("Enter the name to search: ")
        phone_number = phone_book.get(name, "Not found")
        print(f"{name}: {phone_number}")
    elif choice == "3":
        name = input("Enter the name to delete: ")
        if name in phone_book:
            del phone_book[name]
            print("Contact deleted.")
        else:
            print("Contact not found.")
    elif choice == "4":
        if phone_book:
            for name, phone_number in phone_book.items():
                print(f"{name}: {phone_number}")
        else:
            print("Phone book is empty.")
    elif choice == "5":
        print("Exiting phone book.")
    else:
        print("Invalid option. Choose 1 to 5.")


# 7. Invert a dictionary
codes = {"PK": "Pakistan", "SA": "Saudi Arabia", "AE": "UAE"}
inverted_codes = {}

for code, country in codes.items():
    inverted_codes[country] = code

print(inverted_codes)


# 8. Merge marks, adding marks for repeated subjects
term1 = {"Math": 80, "English": 70}
term2 = {"Math": 90, "Science": 85}
merged_marks = {}

for subject, marks in term1.items():
    merged_marks[subject] = marks

for subject, marks in term2.items():
    if subject in merged_marks:
        merged_marks[subject] += marks
    else:
        merged_marks[subject] = marks

print(merged_marks)


# 9. Nested dictionary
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