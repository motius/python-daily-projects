"""Day 009: Hospital Management System.

Tutor and Writer: Ignatius
An educational command-line application using fictional patient and staff records.
Do not use this project to store real patient information.
"""

from dataclasses import asdict, dataclass
from datetime import datetime
import json
from pathlib import Path

DATA_FILE = Path(__file__).with_name("hospital_data.json")
DATE_FORMAT = "%Y-%m-%d %H:%M"


@dataclass
class Patient:
    patient_id: str
    name: str
    age: int
    contact: str


@dataclass
class Doctor:
    doctor_id: str
    name: str
    specialty: str


@dataclass
class Appointment:
    appointment_id: str
    patient_id: str
    doctor_id: str
    scheduled_at: str
    reason: str
    status: str = "BOOKED"


class Hospital:
    """Manage fictional patient records, doctors, and appointments."""

    def __init__(self, data_file: Path = DATA_FILE):
        self.data_file = Path(data_file)
        self.patients: dict[str, Patient] = {}
        self.doctors: dict[str, Doctor] = {}
        self.appointments: dict[str, Appointment] = {}
        self.load()

    @staticmethod
    def _required(value: str, field_name: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError(f"{field_name} is required.")
        return value

    def add_patient(self, patient_id: str, name: str, age: int, contact: str) -> Patient:
        patient_id = self._required(patient_id, "Patient ID")
        name = self._required(name, "Patient name")
        contact = self._required(contact, "Contact")
        if patient_id in self.patients:
            raise ValueError("Patient ID already exists.")
        if isinstance(age, bool) or not isinstance(age, int) or not 0 <= age <= 130:
            raise ValueError("Age must be a whole number between 0 and 130.")
        patient = Patient(patient_id, name, age, contact)
        self.patients[patient_id] = patient
        self.save()
        return patient

    def add_doctor(self, doctor_id: str, name: str, specialty: str) -> Doctor:
        doctor_id = self._required(doctor_id, "Doctor ID")
        name = self._required(name, "Doctor name")
        specialty = self._required(specialty, "Specialty")
        if doctor_id in self.doctors:
            raise ValueError("Doctor ID already exists.")
        doctor = Doctor(doctor_id, name, specialty)
        self.doctors[doctor_id] = doctor
        self.save()
        return doctor

    def search_patients(self, term: str) -> list[Patient]:
        term = term.strip().casefold()
        if not term:
            return []
        return [
            patient for patient in self.patients.values()
            if term in patient.patient_id.casefold() or term in patient.name.casefold()
        ]

    def book_appointment(
        self, appointment_id: str, patient_id: str, doctor_id: str,
        scheduled_at: str, reason: str
    ) -> Appointment:
        appointment_id = self._required(appointment_id, "Appointment ID")
        patient_id = self._required(patient_id, "Patient ID")
        doctor_id = self._required(doctor_id, "Doctor ID")
        reason = self._required(reason, "Appointment reason")
        if appointment_id in self.appointments:
            raise ValueError("Appointment ID already exists.")
        if patient_id not in self.patients:
            raise ValueError("Patient not found.")
        if doctor_id not in self.doctors:
            raise ValueError("Doctor not found.")
        try:
            parsed = datetime.strptime(scheduled_at.strip(), DATE_FORMAT)
        except ValueError:
            raise ValueError("Date must use YYYY-MM-DD HH:MM (24-hour time).") from None
        normalized = parsed.strftime(DATE_FORMAT)

        for existing in self.appointments.values():
            if (
                existing.doctor_id == doctor_id
                and existing.scheduled_at == normalized
                and existing.status == "BOOKED"
            ):
                raise ValueError("Doctor already has a booked appointment at that time.")
            if (
                existing.patient_id == patient_id
                and existing.scheduled_at == normalized
                and existing.status == "BOOKED"
            ):
                raise ValueError("Patient already has a booked appointment at that time.")

        appointment = Appointment(
            appointment_id, patient_id, doctor_id, normalized, reason
        )
        self.appointments[appointment_id] = appointment
        self.save()
        return appointment

    def cancel_appointment(self, appointment_id: str) -> Appointment:
        try:
            appointment = self.appointments[appointment_id.strip()]
        except KeyError:
            raise ValueError("Appointment not found.") from None
        if appointment.status == "CANCELLED":
            raise ValueError("Appointment is already cancelled.")
        appointment.status = "CANCELLED"
        self.save()
        return appointment

    def list_appointments(self, status: str | None = None) -> list[Appointment]:
        appointments = list(self.appointments.values())
        if status is not None:
            appointments = [
                item for item in appointments
                if item.status == status.strip().upper()
            ]
        return sorted(appointments, key=lambda item: item.scheduled_at)

    def save(self) -> None:
        self.data_file.parent.mkdir(parents=True, exist_ok=True)
        data = {
            "patients": {key: asdict(value) for key, value in self.patients.items()},
            "doctors": {key: asdict(value) for key, value in self.doctors.items()},
            "appointments": {
                key: asdict(value) for key, value in self.appointments.items()
            },
        }
        self.data_file.write_text(json.dumps(data, indent=2), encoding="utf-8")

    def load(self) -> None:
        if not self.data_file.exists():
            return
        try:
            data = json.loads(self.data_file.read_text(encoding="utf-8"))
            self.patients = {
                key: Patient(**value) for key, value in data.get("patients", {}).items()
            }
            self.doctors = {
                key: Doctor(**value) for key, value in data.get("doctors", {}).items()
            }
            self.appointments = {
                key: Appointment(**value)
                for key, value in data.get("appointments", {}).items()
            }
        except (json.JSONDecodeError, TypeError, KeyError) as error:
            raise ValueError(f"Hospital data file is invalid: {error}") from error


def run() -> None:
    hospital = Hospital()
    menu = (
        "\n=== HOSPITAL MANAGEMENT SYSTEM ===\n"
        "1. Register patient\n2. Add doctor\n3. Search patients\n"
        "4. Book appointment\n5. Cancel appointment\n"
        "6. List appointments\n0. Exit"
    )
    while True:
        print(menu)
        choice = input("Choose an option: ").strip()
        try:
            if choice == "1":
                patient = hospital.add_patient(
                    input("Patient ID: "), input("Full name: "),
                    int(input("Age: ")), input("Contact: ")
                )
                print(f"Registered {patient.name}.")
            elif choice == "2":
                doctor = hospital.add_doctor(
                    input("Doctor ID: "), input("Full name: "), input("Specialty: ")
                )
                print(f"Added Dr. {doctor.name}.")
            elif choice == "3":
                for patient in hospital.search_patients(input("Name or patient ID: ")):
                    print(f"{patient.patient_id} | {patient.name} | Age {patient.age} | {patient.contact}")
            elif choice == "4":
                appointment = hospital.book_appointment(
                    input("Appointment ID: "), input("Patient ID: "),
                    input("Doctor ID: "), input("Date and time (YYYY-MM-DD HH:MM): "),
                    input("Reason: ")
                )
                print(f"Appointment {appointment.appointment_id} booked.")
            elif choice == "5":
                appointment = hospital.cancel_appointment(input("Appointment ID: "))
                print(f"Appointment {appointment.appointment_id} cancelled.")
            elif choice == "6":
                for item in hospital.list_appointments():
                    patient = hospital.patients[item.patient_id]
                    doctor = hospital.doctors[item.doctor_id]
                    print(
                        f"{item.appointment_id} | {item.scheduled_at} | "
                        f"{patient.name} | Dr. {doctor.name} | "
                        f"{item.status} | {item.reason}"
                    )
            elif choice == "0":
                print("Records saved. Goodbye!")
                break
            else:
                print("Invalid option.")
        except (ValueError, OSError) as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    run()
