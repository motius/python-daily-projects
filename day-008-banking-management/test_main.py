"""Tests for Day 008. Tutor and Writer: Ignatius."""

import tempfile
import unittest
from decimal import Decimal
from pathlib import Path

from main import Bank


class BankTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.bank = Bank(Path(self.temp_dir.name) / "bank_data.json")
        self.bank.create_account("1001", "Ada Lovelace", "1000.00")
        self.bank.create_account("1002", "Grace Hopper", "200.00")

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_account_creation_rejects_duplicate_number(self):
        with self.assertRaises(ValueError):
            self.bank.create_account("1001", "Another Owner")

    def test_deposit_increases_balance(self):
        account = self.bank.deposit("1001", "50.25")
        self.assertEqual(Decimal(account.balance), Decimal("1050.25"))

    def test_withdrawal_decreases_balance(self):
        account = self.bank.withdraw("1001", "125.50")
        self.assertEqual(Decimal(account.balance), Decimal("874.50"))

    def test_withdrawal_rejects_insufficient_funds(self):
        with self.assertRaises(ValueError):
            self.bank.withdraw("1001", "1000.01")

    def test_transfer_updates_both_accounts(self):
        self.bank.transfer("1001", "1002", "300.00")
        self.assertEqual(self.bank.accounts["1001"].balance, "700.00")
        self.assertEqual(self.bank.accounts["1002"].balance, "500.00")

    def test_transfer_rejects_same_account(self):
        with self.assertRaises(ValueError):
            self.bank.transfer("1001", "1001", "10")

    def test_invalid_or_zero_amount_is_rejected(self):
        with self.assertRaises(ValueError):
            self.bank.deposit("1001", "0")
        with self.assertRaises(ValueError):
            self.bank.withdraw("1001", "-5")

    def test_transaction_history_is_recorded(self):
        self.bank.deposit("1001", "25")
        history = self.bank.history("1001")
        self.assertEqual(history[-1].kind, "DEPOSIT")
        self.assertEqual(history[-1].amount, "25.00")

    def test_data_persists_between_instances(self):
        self.bank.deposit("1001", "75")
        reloaded = Bank(self.bank.data_file)
        self.assertEqual(reloaded.accounts["1001"].balance, "1075.00")
        self.assertEqual(len(reloaded.history("1001")), 2)

    def test_unknown_account_is_rejected(self):
        with self.assertRaises(ValueError):
            self.bank.deposit("9999", "10")


if __name__ == "__main__":
    unittest.main()
