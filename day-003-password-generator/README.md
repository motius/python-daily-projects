# Day 003 — Secure Password Generator

**Tutor and Writer: Ignatius**

## Purpose
Generate a random password with a chosen length. The program uses Python's `secrets` module, which is designed for security-sensitive randomness.

## Features
- Choose the password length.
- Include or exclude symbols.
- Guarantees at least one lowercase letter, uppercase letter, and digit.
- Includes a symbol when symbols are enabled.
- Validates lengths and user choices.
- Uses the operating system's secure random source through `secrets`.

## Requirements
- Python 3.10 or newer
- No third-party packages

## Setup and run
Open a terminal in this folder:

```bash
python main.py
```

Enter a length and choose whether to include symbols.

## Example usage
Your output will vary because a fresh password is generated each time.

```text
DAY 003 — SECURE PASSWORD GENERATOR
Password length (minimum 4): 16
Include symbols? (y/n): y

Generated password:
<randomly generated 16-character password>
```

## Run the tests
```bash
python -m unittest -v
```

## Learning objectives
- Importing standard-library modules
- Working with strings and character groups
- Writing reusable functions with parameters and return values
- Validating input and raising exceptions
- Using list operations and joining strings
- Understanding the difference between ordinary pseudo-randomness and security-focused randomness

## Security note
Use a unique password for each account and store it in a reputable password manager. This demo prints a password to the terminal; it does not store, transmit, or assess passwords. Do not use a password generated on a shared or untrusted device.

## Practice challenge
Add an option that lets the user exclude confusing characters such as `0`, `O`, `1`, and `l`, while preserving the required character groups.
