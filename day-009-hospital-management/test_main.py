"""Tests for Day 009. Tutor and Writer: Ignatius."""

import tempfile
import unittest
from pathlib import Path

from main import Hospital


class HospitalTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.hospital = Hospital(Path(self.temp_dir.name) / "hospital_data.json")
        self.hospital.add_patient("P001", "Amina Sample", 24, "0712345678")
        self.hospital.add_patient("P002", "Brian Example", 31, "0700000000")
        self.hospital.add_doctor("D001", "Dr. Wanjiku", "General Practice")
        self.hospital.add_doctor("D002", "Dr. Otieno", "Dentistry")

    def tearDown(self):
        self.temp_dir.cleanup()

    def book_sample(self, appointment_id="A001", patient_id="P001",
                    doctor_id="D001", scheduled_at="2027-02-10 09:30"):
        return self.hospital.book_appointment(
            appointment_id, patient_id, doctor_id, scheduled_at, "Routine check-up"
        )

    def test_register_patient_and_reject_duplicate(self):
        with self.assertRaises(ValueError):
            self.hospital.add_patient("P001", "Duplicate", 20, "0700000001")

    def test_patient_age_is_validated(self):
        with self.assertRaises(ValueError):
            self.hospital.add_patient("P003", "Invalid Age", -1, "0700000001")

    def test_add_doctor_and_reject_duplicate(self):
        with self.assertRaises(ValueError):
            self.hospital.add_doctor("D001", "Duplicate Doctor", "Surgery")

    def test_search_patient_is_case_insensitive(self):
        results = self.hospital.search_patients("AMINA")
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0].patient_id, "P001")

    def test_book_appointment(self):
        appointment = self.book_sample()
        self.assertEqual(appointment.status, "BOOKED")

    def test_doctor_cannot_be_double_booked(self):
        self.book_sample()
        with self.assertRaises(ValueError):
            self.book_sample("A002", "P002", "D001")

    def test_patient_cannot_have_two_appointments_at_same_time(self):
        self.book_sample()
        with self.assertRaises(ValueError):
            self.book_sample("A002", "P001", "D002")

    def test_cancel_appointment(self):
        self.book_sample()
        appointment = self.hospital.cancel_appointment("A001")
        self.assertEqual(appointment.status, "CANCELLED")

    def test_cancelled_slot_can_be_rebooked(self):
        self.book_sample()
        self.hospital.cancel_appointment("A001")
        replacement = self.book_sample("A002", "P002", "D001")
        self.assertEqual(replacement.status, "BOOKED")

    def test_invalid_appointment_datetime_is_rejected(self):
        with self.assertRaises(ValueError):
            self.book_sample(scheduled_at="10 February at 9")

    def test_records_persist_between_instances(self):
        self.book_sample()
        reloaded = Hospital(self.hospital.data_file)
        self.assertEqual(len(reloaded.patients), 2)
        self.assertEqual(len(reloaded.doctors), 2)
        self.assertEqual(reloaded.appointments["A001"].status, "BOOKED")

    def test_unknown_patient_cannot_book(self):
        with self.assertRaises(ValueError):
            self.hospital.book_appointment(
                "A003", "P999", "D001", "2027-02-10 10:00", "Check-up"
            )


if __name__ == "__main__":
    unittest.main()
