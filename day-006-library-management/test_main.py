"""Tests for Day 006. Tutor and Writer: Ignatius."""

import tempfile
import unittest
from pathlib import Path

from main import Library


class LibraryTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.library = Library(Path(self.temp_dir.name) / "library.json")

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_add_and_find_book_case_insensitively(self):
        self.library.add_book("Python Basics", "A. Writer", "ISBN-001")
        self.assertEqual(len(self.library.search("PYTHON")), 1)

    def test_duplicate_isbn_is_rejected(self):
        self.library.add_book("Python Basics", "A. Writer", "ISBN-001")
        with self.assertRaises(ValueError):
            self.library.add_book("Another Book", "B. Writer", "ISBN-001")

    def test_borrow_and_return_updates_status(self):
        self.library.add_book("Python Basics", "A. Writer", "ISBN-001")
        self.library.borrow("ISBN-001")
        self.assertTrue(self.library.books["ISBN-001"].borrowed)
        self.library.return_book("ISBN-001")
        self.assertFalse(self.library.books["ISBN-001"].borrowed)

    def test_cannot_borrow_twice(self):
        self.library.add_book("Python Basics", "A. Writer", "ISBN-001")
        self.library.borrow("ISBN-001")
        with self.assertRaises(ValueError):
            self.library.borrow("ISBN-001")

    def test_data_persists_between_instances(self):
        self.library.add_book("Python Basics", "A. Writer", "ISBN-001")
        restored = Library(self.library.data_file)
        self.assertEqual(restored.books["ISBN-001"].title, "Python Basics")

    def test_available_filter_excludes_borrowed_books(self):
        self.library.add_book("Python Basics", "A. Writer", "ISBN-001")
        self.library.add_book("Clean Code", "C. Author", "ISBN-002")
        self.library.borrow("ISBN-001")
        self.assertEqual([book.isbn for book in self.library.list_books(True)], ["ISBN-002"])


if __name__ == "__main__":
    unittest.main()
