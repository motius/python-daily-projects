"""Day 003: Secure Password Generator.

Tutor and Writer: Ignatius

Uses Python's secrets module for security-sensitive randomness.
"""

import secrets
import string


def generate_password(length: int = 16, include_symbols: bool = True) -> str:
    """Generate a password containing lowercase, uppercase and digits.

    At least one character from each required group is included.
    """
    if length < 3:
        raise ValueError("Password length must be at least 3.")

    groups = [string.ascii_lowercase, string.ascii_uppercase, string.digits]
    if include_symbols:
        groups.append("!@#$%^&*()-_=+[]{}?")

    if length < len(groups):
        raise ValueError(
            f"Password length must be at least {len(groups)} "
            "for the selected character groups."
        )

    # Start with one character from every selected group.
    characters = [secrets.choice(group) for group in groups]
    alphabet = "".join(groups)

    # Fill the remaining positions from the combined alphabet.
    characters.extend(
        secrets.choice(alphabet) for _ in range(length - len(characters))
    )

    # Shuffle so the required characters are not in predictable positions.
    secrets.SystemRandom().shuffle(characters)
    return "".join(characters)


def main() -> None:
    print("DAY 003 — SECURE PASSWORD GENERATOR")
    print("Tutor and Writer: Ignatius")

    try:
        length = int(input("Password length (minimum 4): ").strip())
        symbols_answer = input("Include symbols? (y/n): ").strip().lower()
        if symbols_answer not in {"y", "yes", "n", "no"}:
            raise ValueError("Please answer y or n.")

        password = generate_password(
            length=length,
            include_symbols=symbols_answer in {"y", "yes"},
        )
    except ValueError as error:
        print(f"Input error: {error}")
        return

    print("\nGenerated password:")
    print(password)
    print("\nCopy it to a trusted password manager. Do not reuse passwords.")


if __name__ == "__main__":
    main()
