# Day 009 — Hospital Management System

**Tutor and Writer: Ignatius**

Build a command-line application for managing fictional patient records, doctors, and appointments. This project introduces relationships between records and simple scheduling rules.

## Features

- Register patients with unique IDs and validated ages.
- Add doctors with unique IDs and specialties.
- Search patients by name or patient ID.
- Book appointments using a consistent date-and-time format.
- Prevent a doctor or patient from having two active appointments at the same time.
- Cancel appointments and make the time slot available again.
- List appointments in chronological order.
- Save and load records using a local JSON file.
- Includes automated tests using Python's built-in `unittest`.

## Requirements

- Python 3.10 or newer.
- No third-party packages.

## Run the application

From the repository root:

```bash
cd day-009-hospital-management
python main.py
```

Enter appointment dates in this format: `YYYY-MM-DD HH:MM` using 24-hour time, for example `2027-02-10 09:30`.

The application creates `hospital_data.json` when records are first saved. Keep this file to preserve the practice data between sessions.

## Run the tests

From inside the project folder:

```bash
python -m unittest -v
```

## Example workflow

1. Register a fictional patient with ID `P001`.
2. Add a doctor with ID `D001` and a specialty.
3. Book an appointment for patient `P001` with doctor `D001`.
4. Try booking another patient with the same doctor at the same time. The system should reject the clash.
5. Cancel the first appointment.
6. Book the previously occupied time slot again.

## What you will learn

- Modelling real-world entities with dataclasses.
- Organising related records using dictionaries and unique IDs.
- Validating data before saving it.
- Parsing and sorting date-and-time values.
- Enforcing basic scheduling constraints.
- Persisting related records in JSON.
- Testing successful and invalid operations with `unittest`.

## Important privacy and safety note

This is a programming exercise using fictional data only. It is **not** a clinical system and must not be used to store real patient information. It has no authentication, access control, encryption, audit-grade logging, clinical validation, backups, or regulatory safeguards. Do not use it to make medical decisions or manage real appointments.

## Credit

**Tutor and Writer: Ignatius**

Study the code, run the tests, and extend the project with your own ideas. Use it as a learning reference while writing your own coursework and exercises.
