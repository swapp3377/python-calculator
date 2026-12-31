
import operations


def calculator():

    while True:

        print("\n===== PYTHON CALCULATOR =====")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Exit")

        choice = input("\nChoose an operation: ")

        if choice == "5":
            print("Exiting calculator...")
            break

        if choice not in ["1", "2", "3", "4"]:
            print("Invalid choice. Try again.")
            continue

        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))

        except ValueError:
            print("Please enter valid numbers.")
            continue

        if choice == "1":
            result = operations.add(num1, num2)

        elif choice == "2":
            result = operations.subtract(num1, num2)

        elif choice == "3":
            result = operations.multiply(num1, num2)

        elif choice == "4":
            result = operations.divide(num1, num2)

        print("Result:", result)


calculator()
