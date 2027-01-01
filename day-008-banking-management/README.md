# Day 008 — Banking Management System

**Tutor and Writer: Ignatius**

Create a small command-line banking application that manages customer accounts and records money movements. Practise validating transactions, keeping balances accurate, and saving account data between runs.

## Features

- Create accounts with unique account numbers and owner names.
- View account details and current balance.
- Deposit and withdraw money with validation.
- Transfer funds between two accounts.
- Reject withdrawals and transfers that exceed available funds.
- Keep a timestamped transaction history for each account.
- Save and load accounts using a local JSON file.
- Use Python's `Decimal` type for monetary calculations rather than binary floating-point arithmetic.
- Includes automated tests using `unittest`.

## Requirements

- Python 3.10 or newer.
- No third-party packages.

## Run the application

From the repository root:

```bash
cd day-008-banking-management
python main.py
```

The application creates `bank_data.json` when account data is first saved. Keep this file to preserve your practice data.

## Run the tests

From inside the project folder:

```bash
python -m unittest -v
```

## Example workflow

1. Create account `1001` for `Ada Lovelace` with an opening balance of KSh 1,000.
2. Create account `1002` for `Grace Hopper` with KSh 200.
3. Deposit KSh 250 into account `1001`.
4. Withdraw KSh 100 from account `1001`.
5. Transfer KSh 300 from `1001` to `1002`.
6. View either account's transaction history and confirm the updated balances.

## What you will learn

- Designing classes and dataclasses to represent accounts and transactions.
- Using dictionaries to find records by unique account number.
- Applying validation and handling exceptions.
- Using `Decimal` to represent money more reliably.
- Recording transactions and timestamps.
- Reading and writing structured JSON data.
- Testing successful and rejected operations with unit tests.

## Important limitations

This is an educational simulation, not real banking software. It has no authentication, encryption, database concurrency controls, regulatory safeguards, or integration with a payment provider. Do not store real customer or financial information in it, and do not use it to handle real money.

## Credit

**Tutor and Writer: Ignatius**

Study the code, run the tests, and extend the project with your own ideas. Use it as a learning reference while writing your own coursework and exercises.
