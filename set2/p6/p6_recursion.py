# Name: Liezelle Mangunay
# Section: IV BSIT-C
# Activity: P6 - Recursion Toolkit
# Date: December 4, 2026


# Base case: n <= 1 returns 1 (0! = 1 and 1! = 1).
# Recursive call: n * factorial(n - 1) reduces n toward the base case.
def factorial(n: int) -> int:
    """Return n! recursively without using loops."""
    if n <= 1:
        return 1
    return n * factorial(n - 1)


# Base case: n == 0 returns 0; n == 1 returns 1.
# Recursive call: fibonacci(n - 1) + fibonacci(n - 2) sums the two preceding terms.
def fibonacci(n: int) -> int:
    """Return the nth Fibonacci number (0-indexed: F(0)=0, F(1)=1) recursively."""
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)


def get_fibonacci_sequence(count: int, current: int = 0) -> list[int]:
    """Recursively build a list of the first `count` Fibonacci terms without loops."""
    if current >= count:
        return []
    return [fibonacci(current)] + get_fibonacci_sequence(count, current + 1)


# Base case: n <= 0 returns 0.
# Recursive call: n + sum_numbers(n - 1) adds current n to the sum of 1..(n - 1).
def sum_numbers(n: int) -> int:
    """Return the sum of numbers from 1 to n recursively without using loops."""
    if n <= 0:
        return 0
    return n + sum_numbers(n - 1)


# Base case: empty list (index >= len(items)) returns False; matching element returns True.
# Recursive call: search(items, target, index + 1) checks the next element in the list.
def search(items: list, target, index: int = 0) -> bool:
    """Return True if target is in items, searching recursively without loops."""
    if index >= len(items):
        return False
    if items[index] == target:
        return True
    return search(items, target, index + 1)


def prompt_non_negative_int(label: str) -> int:
    """Prompt until a valid non-negative integer is entered."""
    while True:
        raw_value = input(f"Enter {label} (non-negative integer): ").strip()
        try:
            value = int(raw_value)
            if value >= 0:
                return value
            print("Please enter 0 or a positive integer.")
        except ValueError:
            print("Invalid input! Please enter a valid integer.")


def run_factorial() -> None:
    n = prompt_non_negative_int("n for factorial")
    print(f"Factorial of {n} ({n}!) = {factorial(n)}")


def run_fibonacci() -> None:
    # Ask for count of terms (>= 1) so we can display first n terms and nth term
    while True:
        raw_n = input("Enter n (number of terms, >= 1): ").strip()
        try:
            n = int(raw_n)
            if n >= 1:
                break
            print("Please enter an integer greater than or equal to 1.")
        except ValueError:
            print("Invalid input! Please enter a valid integer.")

    sequence = get_fibonacci_sequence(n)
    nth_term = fibonacci(n - 1)
    print(f"First {n} Fibonacci terms: {sequence}")
    print(f"Term #{n} in the sequence: {nth_term}")


def run_sum_numbers() -> None:
    n = prompt_non_negative_int("n for sum (1 to n)")
    print(f"Sum of numbers from 1 to {n} = {sum_numbers(n)}")


def run_search() -> None:
    raw_items = input("Enter list items separated by commas (e.g., apple, banana, mango): ").strip()
    items = [item.strip() for item in raw_items.split(",") if item.strip()]
    target = input("Enter target value to search for: ").strip()

    found = search(items, target)
    print(f"List: {items}")
    print(f"Target '{target}' found? -> {found}")


def main() -> None:
    while True:
        print("\n=== Recursion Toolkit (P6) ===")
        print("1. Factorial (n!)")
        print("2. Fibonacci (nth term & first n terms)")
        print("3. Sum of Numbers (1 to n)")
        print("4. Recursive List Search")
        print("5. Exit")

        choice = input("Choose an option (1-5): ").strip()
        if choice == "1":
            run_factorial()
        elif choice == "2":
            run_fibonacci()
        elif choice == "3":
            run_sum_numbers()
        elif choice == "4":
            run_search()
        elif choice == "5":
            print("Exiting Recursion Toolkit. Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1 to 5.")


if __name__ == "__main__":
    main()