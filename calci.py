def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: Cannot divide by zero"
    return a / b

def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid number! Please enter again.")

def main():
    while True:
        print("\n--- Simple Calculator ---")
        print("1. Calculate")
        print("2. Clear")
        print("3. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            num1 = get_number("Enter first number: ")
            operator = input("Enter operator (+ - * /): ")
            num2 = get_number("Enter second number: ")

            if operator == "+":
                result = add(num1, num2)
            elif operator == "-":
                result = subtract(num1, num2)
            elif operator == "*":
                result = multiply(num1, num2)
            elif operator == "/":
                result = divide(num1, num2)
            else:
                result = "Invalid operator!"

            print("Result:", result)

        elif choice == "2":
            print("Calculator cleared!")

        elif choice == "3":
            print("Exiting calculator...")
            break

        else:
            print("Invalid choice! Try again.")

if __name__ == "__main__":
    main()