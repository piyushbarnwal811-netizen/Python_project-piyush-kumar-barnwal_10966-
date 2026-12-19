"""
Name: Piyush Kumar Barnwal
Roll Number: RU-25-10966
Unit: Unit 1 - Python Fundamentals, Strings & Tuples
Question Number: 1.1 - Menu-Driven Number Theory & Pattern Suite
"""

import math


def get_valid_int(prompt: str, min_value: int | None = None) -> int:
    """Safely read and explicitly cast an integer with optional lower-bound validation."""
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
        except ValueError:
            print("Invalid input! Please enter a valid integer.")
            continue
        if min_value is not None and value < min_value:
            print(f"Input must be at least {min_value}. Please try again.")
            continue
        return value


def is_prime(n: int) -> bool:
    """Return True if n is a prime number."""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for divisor in range(3, int(n ** 0.5) + 1, 2):
        if n % divisor == 0:
            return False
    return True


def prime_factors(n: int) -> list[int]:
    """Compute the prime factorization of a positive integer n >= 2."""
    factors: list[int] = []
    temp = n
    while temp % 2 == 0:
        factors.append(2)
        temp //= 2
    divisor = 3
    while divisor * divisor <= temp:
        while temp % divisor == 0:
            factors.append(divisor)
            temp //= divisor
        divisor += 2
    if temp > 1:
        factors.append(temp)
    return factors


def is_armstrong(n: int) -> bool:
    """Check whether a non-negative integer is an Armstrong (narcissistic) number."""
    if n < 0:
        return False
    digits = str(n)
    power = len(digits)
    total = 0
    for ch in digits:
        total += int(ch) ** power
    return total == n


def is_palindrome(n: int) -> bool:
    """Check whether a non-negative integer reads the same forward and backward."""
    if n < 0:
        return False
    original = n
    reversed_num = 0
    temp = n
    while temp > 0:
        reversed_num = reversed_num * 10 + (temp % 10)
        temp //= 10
    return original == reversed_num


def compute_gcd(a: int, b: int) -> int:
    """Compute GCD using the Euclidean algorithm with modulo operator."""
    a, b = abs(a), abs(b)
    while b != 0:
        a, b = b, a % b
    return a


def compute_lcm(a: int, b: int) -> int:
    """Compute LCM using arithmetic operators and GCD."""
    if a == 0 or b == 0:
        return 0
    return abs(a * b) // compute_gcd(a, b)


def print_numeric_pyramid(rows: int) -> None:
    """Print a centered palindromic numeric pyramid using nested for loops."""
    print(f"\nNumeric Pyramid ({rows} rows):")
    for i in range(1, rows + 1):
        # Leading spaces for pyramid alignment
        for _ in range(rows - i):
            print("  ", end="")
        # Ascending numbers
        for j in range(1, i + 1):
            print(f"{j} ", end="")
        # Descending numbers
        for j in range(i - 1, 0, -1):
            print(f"{j} ", end="")
        print()


def display_menu() -> None:
    """Display the console menu."""
    print("\n" + "=" * 50)
    print("   NUMBER THEORY & PATTERN SUITE (Q1.1)")
    print("=" * 50)
    print("1. Prime Check & Prime Factorization")
    print("2. Armstrong & Palindrome Verification")
    print("3. GCD & LCM Calculation")
    print("4. Numeric Pyramid Pattern")
    print("5. Future Feature (Placeholder)")
    print("6. Exit")
    print("=" * 50)


def main() -> None:
    """Run the menu-driven console program."""
    while True:
        display_menu()
        raw_choice = input("Enter your choice (1-6): ").strip()

        try:
            choice = int(raw_choice)
        except ValueError:
            print("Invalid choice! Please enter a number from 1 to 6.")
            continue

        if choice == 1:
            num = get_valid_int("Enter a non-negative integer: ", min_value=0)
            prime_status = is_prime(num)
            print(f"\nNumber: {num}")
            print(f"Prime Check: {'Yes, it is prime.' if prime_status else 'No, it is not prime.'}")
            if num >= 2:
                factors = prime_factors(num)
                print(f"Prime Factors: {' x '.join(str(f) for f in factors)}")
            else:
                print("Prime Factors: Not defined for numbers less than 2.")

        elif choice == 2:
            num = get_valid_int("Enter a non-negative integer: ", min_value=0)
            print(f"\nNumber: {num}")
            print(f"Armstrong Number: {'Yes' if is_armstrong(num) else 'No'}")
            print(f"Palindrome Number: {'Yes' if is_palindrome(num) else 'No'}")

        elif choice == 3:
            first = get_valid_int("Enter the first integer: ")
            second = get_valid_int("Enter the second integer: ")
            gcd_val = compute_gcd(first, second)
            lcm_val = compute_lcm(first, second)
            print(f"\nNumbers: {first} and {second}")
            print(f"GCD({first}, {second}) = {gcd_val}")
            print(f"LCM({first}, {second}) = {lcm_val}")
            # Cross-check with math.gcd
            assert gcd_val == math.gcd(first, second)

        elif choice == 4:
            rows = get_valid_int("Enter number of rows (1-9 recommended): ", min_value=1)
            print_numeric_pyramid(rows)

        elif choice == 5:
            # Placeholder for a future number-theory module (e.g., Fibonacci/Collatz)
            pass
            print("\nThis option is reserved as a placeholder for a future update.")

        elif choice == 6:
            print("\nThank you for using the Number Theory & Pattern Suite. Goodbye!")
            break

        else:
            print("Choice out of range! Please select an option between 1 and 6.")
            continue


if __name__ == "__main__":
    main()
