# Day 004 — Personal Expense Tracker

**Tutor and Writer: Ignatius**

## Purpose
A command-line application for recording everyday spending, keeping the records between sessions, and calculating total expenses.

## Features
- Add expenses with a category, description, date, and amount.
- Save records in a CSV file that can be opened in spreadsheet software.
- View all saved expenses and calculate total spending.
- Validate positive amounts and required text fields.
- Use decimal arithmetic for money rather than binary floating-point arithmetic.

## Requirements
- Python 3.10 or newer
- No third-party packages

## Setup and run
Open a terminal in this project folder:

```bash
python main.py
```

The application creates `expenses.csv` beside `main.py` the first time an expense is saved.

## Example usage
```text
DAY 004 — PERSONAL EXPENSE TRACKER
1. Add expense
2. View expenses
3. View total
4. Exit
Choose an option: 1
Category (e.g. Food): Food
Description: Lunch
Amount (KSh): 250.50
Expense saved.
```

## Run tests
```bash
python -m unittest -v
```

## Learning objectives
- Reading and writing CSV data with `csv.DictReader` and `csv.DictWriter`
- Working with filesystem paths using `pathlib.Path`
- Handling dates with `datetime.date`
- Using `Decimal` for accurate monetary calculations
- Separating application logic into reusable functions
- Writing automated tests with `unittest` and temporary files

## Practical concepts
A CSV file stores tabular data as rows and columns. The tracker writes a header once, then appends each new expense as a row. On later runs it reads those rows back, so the data persists after the program closes. `Decimal` avoids common rounding surprises that can occur when money is represented with floating-point numbers.

## Practice challenge
Add a monthly report that groups expenses by category and shows each category's total. Then add an option to export only the current month's expenses to a separate CSV file.
