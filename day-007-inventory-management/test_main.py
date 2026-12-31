"""Tests for Day 007. Tutor and Writer: Ignatius."""

import tempfile
import unittest
from pathlib import Path

from main import Inventory


class InventoryTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.file = Path(self.temp_dir.name) / "inventory.json"
        self.inventory = Inventory(self.file)

    def tearDown(self):
        self.temp_dir.cleanup()

    def add_sample(self):
        return self.inventory.add_product("SKU-1", "Notebook", 10, 50.0, 3)

    def test_add_product_and_reject_duplicate_sku(self):
        self.add_sample()
        with self.assertRaises(ValueError):
            self.inventory.add_product("SKU-1", "Pen", 5, 10.0)

    def test_sale_reduces_stock(self):
        self.add_sample()
        product = self.inventory.sell("SKU-1", 4)
        self.assertEqual(product.quantity, 6)

    def test_sale_cannot_exceed_available_stock(self):
        self.add_sample()
        with self.assertRaises(ValueError):
            self.inventory.sell("SKU-1", 11)

    def test_restock_increases_stock(self):
        self.add_sample()
        product = self.inventory.restock("SKU-1", 5)
        self.assertEqual(product.quantity, 15)

    def test_low_stock_report_uses_reorder_level(self):
        self.inventory.add_product("SKU-2", "Pencil", 2, 5.0, 3)
        self.assertEqual([p.sku for p in self.inventory.low_stock()], ["SKU-2"])

    def test_search_is_case_insensitive(self):
        self.add_sample()
        self.assertEqual(len(self.inventory.search("NOTE")), 1)

    def test_stock_value(self):
        self.add_sample()
        self.assertEqual(self.inventory.stock_value(), 500.0)

    def test_data_persists_between_instances(self):
        self.add_sample()
        reloaded = Inventory(self.file)
        self.assertEqual(reloaded.products["SKU-1"].quantity, 10)

    def test_invalid_quantity_is_rejected(self):
        with self.assertRaises(ValueError):
            self.inventory.add_product("SKU-3", "Eraser", -1, 10.0)


if __name__ == "__main__":
    unittest.main()
