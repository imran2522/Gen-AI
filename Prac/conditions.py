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