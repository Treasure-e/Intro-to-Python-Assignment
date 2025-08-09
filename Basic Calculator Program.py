# This is a Basic Calculator Program

num1 = int(input("Enter the first number (num1): "))
num2 = int(input("Enter the second number (num2): "))
operator = input("Enter any operator of your choice (+, -, *, /): ")

if operator == "+":
    result = num1 + num2
elif operator == "-":
    result = num1 - num2
elif operator == "*":
    result = num1 * num2
elif operator == "/":
    if num2 != 0:
        result = num1 / num2
    else:
        result = "Error! The number cannot be divided by zero."

else:
    print("Please enter a valid number or operator and try again")

print(f"The result of {num1} {operator} {num2} is: {result}")


