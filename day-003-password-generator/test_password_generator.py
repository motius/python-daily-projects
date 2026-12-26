"""Tests for the Day 003 password generator.

Tutor and Writer: Ignatius
"""

import string
import unittest

from main import generate_password


class PasswordGeneratorTests(unittest.TestCase):
    def test_default_password_has_expected_length(self):
        password = generate_password()
        self.assertEqual(len(password), 16)

    def test_password_contains_required_character_groups(self):
        password = generate_password(20)
        self.assertTrue(any(char in string.ascii_lowercase for char in password))
        self.assertTrue(any(char in string.ascii_uppercase for char in password))
        self.assertTrue(any(char in string.digits for char in password))
        self.assertTrue(any(char in "!@#$%^&*()-_=+[]{}?" for char in password))

    def test_symbols_can_be_disabled(self):
        password = generate_password(30, include_symbols=False)
        allowed = string.ascii_letters + string.digits
        self.assertTrue(all(char in allowed for char in password))

    def test_too_short_password_is_rejected(self):
        with self.assertRaises(ValueError):
            generate_password(2)

    def test_length_must_fit_selected_groups(self):
        with self.assertRaises(ValueError):
            generate_password(3, include_symbols=True)


if __name__ == "__main__":
    unittest.main()
