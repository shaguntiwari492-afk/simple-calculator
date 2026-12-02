
# Simple Calculator

ch = "yes"

while ch.lower() == "yes":

    try:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))

        print("\nAvailable operations:")
        print("+  ADDITION")
        print("-  SUBTRACTION")
        print("*  MULTIPLICATION")
        print("/  DIVISION")

        op = input("Enter operator: ")

        if op == "+":
            print("Result:", a + b)

        elif op == "-":
            print("Result:", a - b)

        elif op == "*":
            print("Result:", a * b)

        elif op == "/":
            if b != 0:
                print("Result:", a / b)
            else:
                print("Error: Division by zero is not allowed.")

        else:
            print("Invalid operator!")

    except ValueError:
        print("Error: Please enter valid numbers.")

    ch = input("\nDo you want to continue? Type yes: ")

print("Calculation over!")
