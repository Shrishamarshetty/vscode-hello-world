print("Welcome to Advanced Calculator")

history = []

while True:

    print("\nAvailable Operators:")
    print("+  Addition")
    print("-  Subtraction")
    print("*  Multiplication")
    print("/  Division")
    print("%  Modulus")
    print("** Power")
    print("// Floor Division")

    print("\nType 'history' to view calculations")
    print("Type 'exit' to stop calculator")

    choice = input("\nEnter operator: ")

    if choice == "exit":
        print("Thank you for using Calculator!")
        break

    elif choice == "history":
        print("\nCalculation History:")

        if len(history) == 0:
            print("No calculations yet")
        else:
            for calculation in history:
                print(calculation)

        continue

    if choice not in ["+", "-", "*", "/", "%", "**", "//"]:
        print("Invalid operator!")
        continue

    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

    except ValueError:
        print("Please enter valid numbers!")
        continue

    if choice == "+":
        result = num1 + num2

    elif choice == "-":
        result = num1 - num2

    elif choice == "*":
        result = num1 * num2

    elif choice == "/":
        if num2 == 0:
            print("Cannot divide by zero!")
            continue
        result = num1 / num2

    elif choice == "%":
        if num2 == 0:
            print("Cannot divide by zero!")
            continue
        result = num1 % num2

    elif choice == "**":
        result = num1 ** num2

    elif choice == "//":
        if num2 == 0:
            print("Cannot divide by zero!")
            continue
        result = num1 // num2

    print("Result:", result)

    calculation = f"{num1} {choice} {num2} = {result}"

    history.append(calculation)
