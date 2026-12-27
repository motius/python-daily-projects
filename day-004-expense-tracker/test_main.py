"""Tests for Day 004. Tutor and Writer: Ignatius."""

import tempfile
import unittest
from datetime import date
from decimal import Decimal
from pathlib import Path

from main import add_expense, calculate_total, load_expenses


class ExpenseTrackerTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.data_file = Path(self.temp_dir.name) / "expenses.csv"

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_add_and_load_expense(self):
        add_expense(self.data_file, "food", "Lunch", Decimal("250.50"),
                    date(2026, 12, 27))
        expenses = load_expenses(self.data_file)
        self.assertEqual(len(expenses), 1)
        self.assertEqual(expenses[0]["category"], "Food")
        self.assertEqual(expenses[0]["date"], "2026-12-27")
        self.assertEqual(Decimal(expenses[0]["amount"]), Decimal("250.50"))

    def test_total_multiple_expenses(self):
        add_expense(self.data_file, "Food", "Lunch", Decimal("100"))
        add_expense(self.data_file, "Travel", "Bus", Decimal("60.25"))
        self.assertEqual(calculate_total(load_expenses(self.data_file)),
                         Decimal("160.25"))

    def test_missing_file_is_empty(self):
        self.assertEqual(load_expenses(self.data_file), [])

    def test_reject_non_positive_amount(self):
        with self.assertRaises(ValueError):
            add_expense(self.data_file, "Food", "Lunch", Decimal("0"))

    def test_reject_blank_description(self):
        with self.assertRaises(ValueError):
            add_expense(self.data_file, "Food", "  ", Decimal("10"))


if __name__ == "__main__":
    unittest.main()
