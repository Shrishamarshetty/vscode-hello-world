#calculator code 
import math

num1 = float(input("Enter first number: "))

operator = input("Enter operator (+, -, *, /, sqrt, %): ")

if operator == "sqrt":
    if num1 >= 0:
        result = math.sqrt(num1)
    else:
        result = "Cannot calculate square root of negative number"

else:
    num2 = float(input("Enter second number: "))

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
            result = "Cannot divide by zero"

    elif operator == "%":
        result = (num1 / 100) * num2

    else:
        result = "Invalid operator"

print("Result:", result)