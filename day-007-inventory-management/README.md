# Day 007 — Inventory Management System

**Tutor and Writer: Ignatius**

Build a practical command-line inventory application for a small shop. Add products, record sales, restock items, search the catalogue, and identify products that need replenishment.

## Features

- Register products with a unique SKU, name, quantity, unit price, and reorder level.
- Search products by name or SKU.
- Record sales while preventing stock from becoming negative.
- Restock products using positive whole-number quantities.
- Generate a low-stock report.
- Calculate the total value of current inventory.
- Automatically save and load inventory data in a local JSON file.
- Includes automated tests using Python's built-in `unittest`.

## Requirements

- Python 3.10 or newer.
- No third-party packages.

## Run the application

From the repository root:

```bash
cd day-007-inventory-management
python main.py
```

The application creates `inventory.json` when data is first saved. Keep this file to preserve your inventory between sessions.

## Run the tests

From inside the project folder:

```bash
python -m unittest -v
```

## Example workflow

1. Add a product with SKU `SKU-001`, name `Notebook`, quantity `20`, and price `50`.
2. Record a sale of 4 notebooks.
3. Restock 10 notebooks when new stock arrives.
4. Search for `notebook` to find the product.
5. Set a reorder level and view the low-stock report.
6. Check the total value of the remaining inventory.

## What you will learn

- Creating and using classes and dataclasses.
- Storing objects in dictionaries using unique identifiers.
- Validating user input and raising exceptions.
- Updating state through business operations.
- Reading and writing structured JSON data.
- Writing unit tests for normal and invalid operations.
- Separating application logic from the command-line interface.

## Important design notes

The stock value is calculated as quantity multiplied by unit price. This is a learning project, not a complete accounting or point-of-sale system. It does not yet track individual transactions, tax, suppliers, or user permissions.

## Credit

**Tutor and Writer: Ignatius**

Learn the logic, experiment with the code, and build your own version. Use this project as a reference while doing your own coursework and exercises.
