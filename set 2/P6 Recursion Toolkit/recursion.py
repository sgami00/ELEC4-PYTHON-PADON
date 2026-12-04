# Full Name: Martin Angel Padon
# Section: IV-BSIT B
# Activity: P6 - Recursion Toolkit
# Date: December 4, 2026

# Base case: 0! and 1! are 1.
# Recursive call: n * factorial(n - 1).
def factorial(n):
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    if n <= 1:
        return 1
    return n * factorial(n - 1)


# Base case: Fibonacci(0) = 0 and Fibonacci(1) = 1.
# Recursive call: fibonacci(n - 1) + fibonacci(n - 2).
def fibonacci(n):
    if n < 0:
        raise ValueError("Fibonacci index cannot be negative.")
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


# Base case: sum_numbers(0) = 0.
# Recursive call: n + sum_numbers(n - 1).
def sum_numbers(n):
    if n < 0:
        raise ValueError("Enter a non-negative integer.")
    if n == 0:
        return 0
    return n + sum_numbers(n - 1)


# Base case: an empty list means the target was not found.
# Recursive call: search the remaining list after checking its first item.
def search(items, target):
    if not items:
        return False
    if items[0] == target:
        return True
    return search(items[1:], target)


def get_non_negative_integer(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value < 0:
                print("Please enter zero or a positive integer.")
                continue
            return value
        except ValueError:
            print("Invalid input. Enter a whole number.")


def main():
    while True:
        print("\n===== RECURSION TOOLKIT =====")
        print("1. Factorial")
        print("2. Fibonacci")
        print("3. Sum from 1 to n")
        print("4. Search a list")
        print("5. Exit")
        choice = input("Choose an option: ").strip()

        try:
            if choice == "1":
                n = get_non_negative_integer("Enter n: ")
                print(f"{n}! = {factorial(n)}")

            elif choice == "2":
                n = get_non_negative_integer("How many terms? ")
                terms = [fibonacci(i) for i in range(n)]
                print("First", n, "terms:", terms)
                if n > 0:
                    print(f"Fibonacci({n - 1}) = {fibonacci(n - 1)}")
                else:
                    print("No terms requested.")

            elif choice == "3":
                n = get_non_negative_integer("Enter n: ")
                print(f"Sum from 1 to {n} = {sum_numbers(n)}")

            elif choice == "4":
                raw = input("Enter list items separated by commas: ")
                items = [item.strip() for item in raw.split(",") if item.strip()]
                target = input("Enter target to search: ").strip()
                print("Found." if search(items, target) else "Not found.")

            elif choice == "5":
                print("Goodbye!")
                break

            else:
                print("Invalid choice. Select 1-5.")

        except RecursionError:
            print("That input is too large for this recursive demonstration.")


if __name__ == "__main__":
    main()
