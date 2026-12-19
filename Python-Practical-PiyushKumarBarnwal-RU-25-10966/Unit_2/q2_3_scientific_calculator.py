"""
Name: Piyush Kumar Barnwal
Roll Number: RU-25-10966
Unit: Unit 2 - Python Collections, Modules & Functions
Question Number: 2.3 - Fault-Tolerant Scientific Calculator & Logger
"""

from datetime import datetime
import math


class NegativeSqrtError(ValueError):
    """Custom exception raised when attempting the square root of a negative number."""


def read_float(prompt: str) -> float:
    """Read and convert user input to float (raises ValueError on invalid input)."""
    raw = input(prompt).strip()
    return float(raw)


def add(a: float, b: float) -> tuple[str, float]:
    return f"{a} + {b}", a + b


def subtract(a: float, b: float) -> tuple[str, float]:
    return f"{a} - {b}", a - b


def multiply(a: float, b: float) -> tuple[str, float]:
    return f"{a} * {b}", a * b


def divide(a: float, b: float) -> tuple[str, float]:
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return f"{a} / {b}", a / b


def power(base: float, exponent: float) -> tuple[str, float]:
    result = math.pow(base, exponent)
    return f"{base} ^ {exponent}", result


def square_root(x: float) -> tuple[str, float]:
    if x < 0:
        raise NegativeSqrtError(f"Square root of negative number ({x}) is not real.")
    return f"sqrt({x})", math.sqrt(x)


def logarithm(x: float, base: float = math.e) -> tuple[str, float]:
    if x <= 0:
        raise ValueError("Logarithm argument must be strictly positive (x > 0).")
    if base <= 0 or base == 1:
        raise ValueError("Logarithm base must be positive and not equal to 1.")
    label = f"ln({x})" if math.isclose(base, math.e) else f"log_{base}({x})"
    return label, math.log(x, base)


def trig_operation(func_name: str, angle_deg: float) -> tuple[str, float]:
    rad = math.radians(angle_deg)
    if func_name == "sin":
        return f"sin({angle_deg}°)", math.sin(rad)
    if func_name == "cos":
        return f"cos({angle_deg}°)", math.cos(rad)
    if func_name == "tan":
        # Check for odd multiples of 90 degrees
        if math.isclose(abs(angle_deg % 180), 90.0, abs_tol=1e-9):
            raise ZeroDivisionError(f"tan({angle_deg}°) is undefined (division by zero).")
        return f"tan({angle_deg}°)", math.tan(rad)
    raise ValueError(f"Unsupported trigonometric function: {func_name}")


def record_history(history: list[dict], expression: str, result: float) -> None:
    """Append a valid calculation record to the in-memory history list."""
    history.append(
        {
            "id": len(history) + 1,
            "timestamp": datetime.now().strftime("%H:%M:%S"),
            "expression": expression,
            "result": round(result, 8) if abs(result) < 1e12 else result,
        }
    )


def display_history(history: list[dict]) -> None:
    """Print all valid calculations recorded in memory."""
    print("\n" + "-" * 58)
    print("CALCULATION HISTORY")
    print("-" * 58)
    if not history:
        print("No valid calculations recorded yet.")
    else:
        for entry in history:
            print(
                f"#{entry['id']:<3} [{entry['timestamp']}] "
                f"{entry['expression']} = {entry['result']}"
            )
    print("-" * 58)


def display_menu() -> None:
    print("\n" + "=" * 54)
    print("   FAULT-TOLERANT SCIENTIFIC CALCULATOR (Q2.3)")
    print("=" * 54)
    print("1. Addition (+)          6. Square Root (sqrt)")
    print("2. Subtraction (-)       7. Logarithm (ln / custom base)")
    print("3. Multiplication (*)    8. Trigonometry (sin / cos / tan)")
    print("4. Division (/)          9. View Calculation History")
    print("5. Power (a ^ b)         0. Exit")
    print("=" * 54)


def main() -> None:
    """Run the modular scientific calculator with try-except-else-finally auditing."""
    history: list[dict] = []
    attempt_count = 0

    while True:
        display_menu()
        choice = input("Select an operation (0-9): ").strip()

        if choice == "0":
            print("\nExiting calculator.")
            display_history(history)
            break

        if choice == "9":
            display_history(history)
            continue

        if choice not in {"1", "2", "3", "4", "5", "6", "7", "8"}:
            print("Invalid menu option. Please choose between 0 and 9.")
            continue

        attempt_count += 1
        status = "FAILED"
        expression = ""
        result = None

        try:
            if choice == "1":
                expression, result = add(read_float("First number: "), read_float("Second number: "))
            elif choice == "2":
                expression, result = subtract(read_float("First number: "), read_float("Second number: "))
            elif choice == "3":
                expression, result = multiply(read_float("First number: "), read_float("Second number: "))
            elif choice == "4":
                expression, result = divide(read_float("Numerator: "), read_float("Denominator: "))
            elif choice == "5":
                expression, result = power(read_float("Base: "), read_float("Exponent: "))
            elif choice == "6":
                expression, result = square_root(read_float("Enter number: "))
            elif choice == "7":
                x = read_float("Enter value (x > 0): ")
                base_str = input("Enter base (press Enter for natural log e): ").strip()
                if base_str == "":
                    expression, result = logarithm(x)
                else:
                    expression, result = logarithm(x, float(base_str))
            elif choice == "8":
                fn = input("Function (sin/cos/tan): ").strip().lower()
                angle = read_float("Angle in degrees: ")
                expression, result = trig_operation(fn, angle)

        except NegativeSqrtError as exc:
            print(f"[Custom Exception - NegativeSqrtError] {exc}")
        except ZeroDivisionError as exc:
            print(f"[ZeroDivisionError] {exc}")
        except OverflowError as exc:
            print(f"[OverflowError] Result exceeded numeric range: {exc}")
        except ValueError as exc:
            print(f"[ValueError] Invalid numeric input or domain error: {exc}")
        else:
            status = "SUCCESS"
            record_history(history, expression, result)
            print(f"Result: {expression} = {result:.8g}")
        finally:
            print(
                f"[AUDIT] Attempt #{attempt_count} | Status: {status} | "
                f"Valid History Entries: {len(history)}"
            )


if __name__ == "__main__":
    main()
