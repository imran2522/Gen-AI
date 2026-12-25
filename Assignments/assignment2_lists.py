"""Practice list creation, indexing, methods, comprehensions, and loops."""

# 1. Basic operations
fruits = ["banana", "orange", "grapes", "peach", "pear"]
print(f"First fruit: {fruits[0]}")
print(f"Last fruit: {fruits[-1]}")
fruits.append("mango")
fruits.insert(1, "apple")
print(f"Final list: {fruits}")
print(f"Length: {len(fruits)}")

# 2. Sum and average
marks = [78, 85, 62, 90, 71]
total = 0
highest = marks[0]
lowest = marks[0]

for mark in marks:
    total += mark
    if mark > highest:
        highest = mark
    if mark < lowest:
        lowest = mark

average = total / len(marks)
print(f"Total: {total}, Average: {average:.2f}, Highest: {highest}, Lowest: {lowest}")

# 3. Even and odd split
nums = [12, 7, 33, 40, 18, 5, 21]
even_numbers = []
odd_numbers = []

for number in nums:
    if number % 2 == 0:
        even_numbers.append(number)
    else:
        odd_numbers.append(number)

print(f"Even numbers: {even_numbers}")
print(f"Odd numbers: {odd_numbers}")

# 4. Manual reverse
numbers = [1, 2, 3, 4, 5]
reversed_numbers = []
index = len(numbers) - 1

while index >= 0:
    reversed_numbers.append(numbers[index])
    index -= 1

print(f"Reversed list: {reversed_numbers}")

# 5. Remove duplicates while keeping the original order
items = [3, 5, 3, 8, 5, 9, 1, 8]
unique_items = []

for item in items:
    if item not in unique_items:
        unique_items.append(item)

print(f"Without duplicates: {unique_items}")

# 6. Second largest distinct number
values = [45, 12, 89, 67, 89, 23]
largest = values[0]
second_largest = None

for value in values:
    if value > largest:
        second_largest = largest
        largest = value
    elif value < largest and (second_largest is None or value > second_largest):
        second_largest = value

print(f"Second largest: {second_largest}")

# 7. Shopping list
shopping_list = []
item = input("Enter an item (or 'done' to finish): ").strip()

while item.lower() != "done":
    shopping_list.append(item)
    item = input("Enter an item (or 'done' to finish): ").strip()

index = 0
while index < len(shopping_list):
    print(f"{index + 1}. {shopping_list[index]}")
    index += 1

# 8. Common elements
a = [1, 2, 3, 4, 5]
b = [4, 5, 6, 7]
common_elements = []

for number in a:
    if number in b:
        common_elements.append(number)

print(f"Common elements: {common_elements}")

# 9. List comprehensions
one_to_ten = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
one_to_fifty = [
    1, 2, 3, 4, 5, 6, 7, 8, 9, 10,
    11, 12, 13, 14, 15, 16, 17, 18, 19, 20,
    21, 22, 23, 24, 25, 26, 27, 28, 29, 30,
    31, 32, 33, 34, 35, 36, 37, 38, 39, 40,
    41, 42, 43, 44, 45, 46, 47, 48, 49, 50,
]
names = ["ali", "sara", "ahmed"]

squares = [number * number for number in one_to_ten]
divisible_by_seven = [number for number in one_to_fifty if number % 7 == 0]
uppercase_names = [name.upper() for name in names]
print(f"Squares: {squares}")
print(f"Divisible by 7: {divisible_by_seven}")
print(f"Uppercase names: {uppercase_names}")

# 10. Nested list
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