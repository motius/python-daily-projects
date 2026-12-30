# Day 006 — Library Management System

**Tutor and Writer: Ignatius**

A command-line application for managing a small library. Add books, search the catalogue, borrow and return books, and keep the catalogue between runs using a local JSON file.

## Features

- Add books with a title, author, and unique ISBN.
- Search by title, author, or ISBN (case-insensitive).
- Borrow and return books with validation.
- List all books or only available books.
- Save and load catalogue data from `library.json` automatically.
- Run automated tests using Python's built-in `unittest` module.

## Requirements

- Python 3.10 or newer.
- No third-party packages are required.

## Setup and run

From the repository root:

```bash
cd day-006-library-management
python main.py
```

Choose an option from the menu. The first run creates `library.json` in this folder when you add a book. Keep that file if you want your catalogue to persist.

## Example usage

1. Choose **1. Add book**.
2. Enter a title such as `Python Crash Course`, an author, and an ISBN such as `9781593279288`.
3. Choose **3. Search books** and search for `python`.
4. Choose **4. Borrow book** and enter the ISBN.
5. Choose **6. List available books** to see that the borrowed title is no longer available.
6. Choose **5. Return book** to make it available again.

## Run the tests

```bash
python -m unittest -v
```

## Learning objectives

By completing this project, learners practise:

- Defining classes and creating objects with `dataclass`.
- Encapsulating related data and behaviour in a `Library` class.
- Using dictionaries for fast lookup and lists for catalogue results.
- Writing reusable methods, validating input, and raising exceptions.
- Reading and writing JSON files for simple persistence.
- Separating application logic from the command-line interface.
- Testing normal behaviour and error cases with `unittest` and temporary files.

## Project structure

```text
day-006-library-management/
├── main.py
├── test_main.py
└── README.md
```

---

Created for the Python Daily Projects learning series.

**Tutor and Writer: Ignatius**
