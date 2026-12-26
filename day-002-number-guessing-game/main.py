"""Day 002: Number Guessing Game.

Tutor and Writer: Ignatius
"""

import random


def play_game() -> None:
    """Run one round of the number guessing game."""
    secret_number = random.randint(1, 100)
    attempts = 0

    print("\nI'm thinking of a number between 1 and 100.")

    while True:
        raw_guess = input("Your guess (or q to quit): ").strip()
        if raw_guess.lower() == "q":
            print(f"The number was {secret_number}.")
            return

        try:
            guess = int(raw_guess)
        except ValueError:
            print("Please enter a whole number.")
            continue

        if not 1 <= guess <= 100:
            print("Choose a number from 1 to 100.")
            continue

        attempts += 1

        if guess < secret_number:
            print("Too low. Try again!")
        elif guess > secret_number:
            print("Too high. Try again!")
        else:
            print(f"Correct! You got it in {attempts} attempt(s).")
            return


def main() -> None:
    print("DAY 002 — NUMBER GUESSING GAME")
    while True:
        play_game()
        again = input("\nPlay another round? (y/n): ").strip().lower()
        if again not in {"y", "yes"}:
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
