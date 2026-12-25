PI = 3.14159


# 1. Greeting function
def greet(name, city="Islamabad"):
    return f"Hello {name} from {city}!"


print(greet("Ali"))
print(greet("Ali", "Lahore"))


# 2. Area calculator
def rectangle_area(length, width):
    return length * width


def circle_area(radius):
    area = PI * radius * radius
    scaled_area = area * 100 + 0.5
    return (scaled_area // 1) / 100


print("Rectangle area:", rectangle_area(5, 3))
print("Circle area:", circle_area(7))


# 3. Prime check
def is_prime(n):
    if n <= 1:
        return False

    divisor = 2
    while divisor * divisor <= n:
        if n % divisor == 0:
            return False
        divisor += 1

    return True


print("Primes between 1 and 50:")
number = 1
while number <= 50:
    if is_prime(number):
        print(number)
    number += 1


# 4. List statistics
def get_stats(numbers):
    if not numbers:
        raise ValueError("numbers must not be empty")

    smallest = numbers[0]
    largest = numbers[0]
    total = 0
    count = 0

    for number in numbers:
        if number < smallest:
            smallest = number
        if number > largest:
            largest = number
        total += number
        count += 1

    return smallest, largest, total / count


minimum, maximum, average = get_stats([10, 20, 30, 40])
print("Minimum:", minimum, "Maximum:", maximum, "Average:", average)


# 5. Temperature converter
def celsius_to_fahrenheit(c):
    return c * 9 / 5 + 32


def fahrenheit_to_celsius(f):
    return (f - 32) * 5 / 9


def convert(value, unit):
    if unit == "C":
        return celsius_to_fahrenheit(value)
    if unit == "F":
        return fahrenheit_to_celsius(value)
    raise ValueError('unit must be "C" or "F"')


print("100 C in Fahrenheit:", convert(100, "C"))
print("212 F in Celsius:", convert(212, "F"))


# 6. String utility
def count_vowels(text):
    vowels = "aeiouAEIOU"
    count = 0

    for character in text:
        if character in vowels:
            count += 1

    return count


def reverse_words(sentence):
    current_word = ""
    reversed_sentence = ""

    for character in sentence:
        if character == " " or character == "\t" or character == "\n":
            if current_word:
                if reversed_sentence:
                    reversed_sentence = current_word + " " + reversed_sentence
                else:
                    reversed_sentence = current_word
                current_word = ""
        else:
            current_word += character

    if current_word:
        if reversed_sentence:
            reversed_sentence = current_word + " " + reversed_sentence
        else:
            reversed_sentence = current_word

    return reversed_sentence


print("Vowels in 'Hello Ali':", count_vowels("Hello Ali"))
print("Reversed words:", reverse_words("I love Python"))


# 7. Grade report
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