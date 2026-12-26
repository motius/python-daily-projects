# Day 002 — Number Guessing Game

**Tutor and Writer: Ignatius**

## Purpose
A terminal game in which the computer chooses a secret number and the player tries to guess it.

## Features
- Random secret number from 1 to 100.
- Hints tell the player whether a guess is too high or too low.
- Counts valid guesses.
- Rejects non-integer input and values outside the range.
- Supports quitting a round with `q` and replaying.

## Requirements
- Python 3.10 or newer
- No external packages

## Run
Open a terminal in this folder and run:

```bash
python main.py
```

## Example
```text
I'm thinking of a number between 1 and 100.
Your guess: 40
Too low. Try again!
Your guess: 70
Too high. Try again!
Your guess: 55
Correct! You got it in 3 attempt(s).
```

## Learning objectives
- Importing and using Python's `random` module
- While loops and conditional statements
- Converting and validating user input
- Tracking a counter
- Breaking a problem into functions

## Practice challenge
Add difficulty levels: easy (1–50), normal (1–100), and hard (1–500). Give the player a limited number of guesses.
