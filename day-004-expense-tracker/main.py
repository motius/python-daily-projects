"""Day 004: Personal Expense Tracker.

Tutor and Writer: Ignatius
"""

import csv
from datetime import date
from decimal import Decimal, InvalidOperation
from pathlib import Path

FIELDS = ("date", "category", "description", "amount")


def add_expense(path: Path, category: str, description: str, amount: Decimal,
                expense_date: date | None = None) -> None:
    """Append a validated expense to a CSV file."""
    if not category.strip() or not description.strip():
        raise ValueError("Category and description cannot be empty.")
    if not amount.is_finite() or amount <= 0:
        raise ValueError("Amount must be a positive number.")

    path.parent.mkdir(parents=True, exist_ok=True)
    file_exists = path.exists() and path.stat().st_size > 0
    with path.open("a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        if not file_exists:
            writer.writeheader()
        writer.writerow({
            "date": (expense_date or date.today()).isoformat(),
            "category": category.strip().title(),
            "description": description.strip(),
            "amount": f"{amount:.2f}",
        })


def load_expenses(path: Path) -> list[dict[str, str]]:
    """Read all saved expenses, returning an empty list if no file exists."""
    if not path.exists():
        return []
    with path.open("r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def calculate_total(expenses: list[dict[str, str]]) -> Decimal:
    """Return the total of all expense amounts."""
    return sum((Decimal(item["amount"]) for item in expenses), Decimal("0.00"))


def print_expenses(expenses: list[dict[str, str]]) -> None:
    if not expenses:
        print("No expenses recorded yet.")
        return
    print("\nDATE        CATEGORY       DESCRIPTION                 AMOUNT")
    print("-" * 68)
    for item in expenses:
        print(f"{item['date']:<11}{item['category']:<15}"
              f"{item['description'][:26]:<27} KSh {Decimal(item['amount']):.2f}")
    print("-" * 68)
    print(f"TOTAL: KSh {calculate_total(expenses):.2f}")


def main() -> None:
    data_file = Path(__file__).with_name("expenses.csv")
    print("DAY 004 — PERSONAL EXPENSE TRACKER")
    while True:
        print("\n1. Add expense\n2. View expenses\n3. View total\n4. Exit")
        choice = input("Choose an option: ").strip()
        if choice == "1":
            try:
                category = input("Category (e.g. Food): ")
                description = input("Description: ")
                amount = Decimal(input("Amount (KSh): ").strip())
                add_expense(data_file, category, description, amount)
                print("Expense saved.")
            except (InvalidOperation, ValueError) as error:
                print(f"Could not save expense: {error}")
        elif choice == "2":
            print_expenses(load_expenses(data_file))
        elif choice == "3":
            total = calculate_total(load_expenses(data_file))
            print(f"Total spending: KSh {total:.2f}")
        elif choice == "4":
            print("Your records are saved. Goodbye!")
            break
        else:
            print("Please choose 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
