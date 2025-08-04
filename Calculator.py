# Basic Calculator Program

# Example:
# If the user enters:
#   First number: 10
#   Second number: 5
#   Operation: +
# The output will be:
#   10.0 + 5.0 = 15.0

# Get the first number from the user
num1 = float(input("Enter the first number: "))

# Get the second number from the user
num2 = float(input("Enter the second number: "))

# Get the operation (+, -, *, /)
operation = input("Enter the operation (+, -, *, /): ")

# Check the operation and do the math
if operation == "+":
    result = num1 + num2
    print(num1, "+", num2, "=", result)
elif operation == "-":
    result = num1 - num2
    print(num1, "-", num2, "=", result)
elif operation == "*":
    result = num1 * num2
    print(num1, "*", num2, "=", result)
elif operation == "/":
    if num2 != 0:
        result = num1 / num2
        print(num1, "/", num2, "=", result)
    else:
        print("You cannot divide by zero.")
else:
    print("That operation is not supported.")
