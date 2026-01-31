def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def main():
    operations = {
        "1": ("Add", add),
        "2": ("Subtract", subtract),
        "3": ("Multiply", multiply),
        "4": ("Divide", divide),
    }

    while True:
        print("\nSimple Calculator")
        print("-----------------")
        print("1) Add")
        print("2) Subtract")
        print("3) Multiply")
        print("4) Divide")
        print("q) Quit")

        choice = input("Choose an option: ").strip().lower()

        if choice == "q":
            break

        if choice not in operations:
            print("Invalid choice. Try again.")
            continue

        try:
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))

            name, func = operations[choice]
            result = func(a, b)

            print(f"Result ({name}): {result}")

        except ValueError as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()