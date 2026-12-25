"""Day 001: Command-line calculator.

Tutor and Writer: Ignatius
"""

def calculate(first: float, operator: str, second: float) -> float:
    """Perform a basic arithmetic operation."""
    if operator == "+":
        return first + second
    if operator == "-":
        return first - second
    if operator == "*":
        return first * second
    if operator == "/":
        if second == 0:
            raise ZeroDivisionError("Cannot divide by zero.")
        return first / second
    raise ValueError("Unsupported operator. Use +, -, *, or /.")


def main() -> None:
    print("DAY 001 — PYTHON CALCULATOR")
    print("Enter q at any prompt to quit.")
    while True:
        try:
            first_text = input("\nFirst number: ").strip()
            if first_text.lower() == "q":
                break
            first = float(first_text)
            operator = input("Operator (+, -, *, /): ").strip()
            if operator.lower() == "q":
                break
            second_text = input("Second number: ").strip()
            if second_text.lower() == "q":
                break
            second = float(second_text)
            print(f"Result: {calculate(first, operator, second):g}")
        except ValueError as error:
            print(f"Input error: {error}")
        except ZeroDivisionError as error:
            print(f"Math error: {error}")
    print("Goodbye!")


if __name__ == "__main__":
    main()
