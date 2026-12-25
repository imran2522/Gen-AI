# 1. Positive, negative or zero
number = float(input("Enter a number: "))

if number > 0:
    print("Positive")
elif number < 0:
    print("Negative")
else:
    print("Zero")


# 2. Even or odd
number = int(input("Enter an integer: "))

if number % 2 == 0:
    print("Even")
else:
    print("Odd")


# 3. Largest of three
first = int(input("Enter the first number: "))
second = int(input("Enter the second number: "))
third = int(input("Enter the third number: "))

if first >= second and first >= third:
    largest = first
elif second >= first and second >= third:
    largest = second
else:
    largest = third

print("Largest:", largest)


# 4. Grade calculator
marks = int(input("Enter marks (0 to 100): "))

if marks < 0 or marks > 100:
    print("Invalid marks")
elif marks >= 90:
    print("Grade: A+")
elif marks >= 80:
    print("Grade: A")
elif marks >= 70:
    print("Grade: B")
elif marks >= 60:
    print("Grade: C")
elif marks >= 50:
    print("Grade: D")
else:
    print("Fail")


# 5. Leap year
year = int(input("Enter a year: "))

if year % 400 == 0:
    print("Leap year")
elif year % 100 == 0:
    print("Not a leap year")
elif year % 4 == 0:
    print("Leap year")
else:
    print("Not a leap year")


# 6. Login system
username = input("Enter username: ")
password = input("Enter password: ")

if username != "admin":
    print("User not found")
elif password == "1234":
    print("Login successful")
else:
    print("Wrong password")


# 7. Electricity bill
units = int(input("Enter units consumed: "))

if units <= 100:
    bill = units * 10
elif units <= 200:
    bill = (100 * 10) + ((units - 100) * 15)
else:
    bill = (100 * 10) + (100 * 15) + ((units - 200) * 20)

print("Total bill: Rs.", bill)


# 8. Triangle type
side1 = float(input("Enter the first side: "))
side2 = float(input("Enter the second side: "))
side3 = float(input("Enter the third side: "))

if side1 > 0 and side2 > 0 and side3 > 0:
    if side1 + side2 > side3 and side1 + side3 > side2 and side2 + side3 > side1:
        if side1 == side2 and side2 == side3:
            print("Equilateral")
        elif side1 == side2 or side1 == side3 or side2 == side3:
            print("Isosceles")
        else:
            print("Scalene")
    else:
        print("Cannot form a triangle")
else:
    print("Cannot form a triangle")


# 9. Simple calculator
first_number = float(input("Enter the first number: "))
operator = input("Enter an operator (+, -, *, /, %): ")
second_number = float(input("Enter the second number: "))

if operator == "+":
    print("Result:", first_number + second_number)
elif operator == "-":
    print("Result:", first_number - second_number)
elif operator == "*":
    print("Result:", first_number * second_number)
elif operator == "/":
    if second_number == 0:
        print("Cannot divide by zero")
    else:
        print("Result:", first_number / second_number)
elif operator == "%":
    if second_number == 0:
        print("Cannot divide by zero")
    else:
        print("Result:", first_number % second_number)
else:
    print("Invalid operator")