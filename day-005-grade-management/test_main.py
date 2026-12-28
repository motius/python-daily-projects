"""Unit tests for Day 005.

Tutor and Writer: Ignatius
"""

import tempfile
import unittest
from pathlib import Path

from main import (
    add_grade,
    average_grade,
    build_report,
    letter_grade,
    load_students,
    save_students,
)


class GradeManagerTests(unittest.TestCase):
    def test_add_grade_strips_name_and_groups_case_insensitively(self):
        students = {}
        add_grade(students, "  Amina  ", 80)
        add_grade(students, "amina", 90)
        self.assertEqual(students, {"Amina": [80.0, 90.0]})

    def test_add_grade_rejects_invalid_values(self):
        for grade in (-1, 101, True, "eighty"):
            with self.subTest(grade=grade):
                with self.assertRaises(ValueError):
                    add_grade({}, "Amina", grade)

    def test_empty_name_is_rejected(self):
        with self.assertRaises(ValueError):
            add_grade({}, "   ", 70)

    def test_average_grade(self):
        self.assertEqual(average_grade([70, 80, 90]), 80)

    def test_average_requires_grades(self):
        with self.assertRaises(ValueError):
            average_grade([])

    def test_letter_grade_boundaries(self):
        expected = {80: "A", 70: "B", 60: "C", 50: "D", 49.9: "E"}
        for score, letter in expected.items():
            with self.subTest(score=score):
                self.assertEqual(letter_grade(score), letter)

    def test_report_is_sorted_by_average_descending(self):
        students = {"Ben": [60], "Amina": [90, 80], "Chris": [70]}
        report = build_report(students)
        self.assertEqual([row["name"] for row in report], ["Amina", "Chris", "Ben"])

    def test_json_save_and_load_round_trip(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "students.json"
            original = {"Amina": [80.0, 90.0]}
            save_students(original, path)
            self.assertEqual(load_students(path), original)

    def test_missing_file_returns_empty_dictionary(self):
        with tempfile.TemporaryDirectory() as folder:
            self.assertEqual(load_students(Path(folder) / "missing.json"), {})


if __name__ == "__main__":
    unittest.main()
