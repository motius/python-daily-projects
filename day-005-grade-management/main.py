"""Day 005: Student Grade Management System.

Tutor and Writer: Ignatius
"""

import json
from pathlib import Path

DATA_FILE = Path(__file__).with_name("students.json")


def load_students(path: Path = DATA_FILE) -> dict[str, list[float]]:
    """Load student records, returning an empty collection if none exists."""
    if not path.exists():
        return {}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as error:
        raise ValueError("The student data file contains invalid JSON.") from error
    if not isinstance(data, dict):
        raise ValueError("Student data must be a JSON object.")
    return data


def save_students(students: dict[str, list[float]], path: Path = DATA_FILE) -> None:
    """Save student records as readable JSON."""
    path.write_text(json.dumps(students, indent=4), encoding="utf-8")


def add_grade(students: dict[str, list[float]], name: str, grade: float) -> None:
    """Add a grade for a student after validating the input."""
    name = name.strip()
    if not name:
        raise ValueError("Student name cannot be empty.")
    if isinstance(grade, bool) or not isinstance(grade, (int, float)) or not 0 <= grade <= 100:
        raise ValueError("Grade must be a number between 0 and 100.")

    existing_name = next((key for key in students if key.casefold() == name.casefold()), name)
    students.setdefault(existing_name, []).append(float(grade))


def average_grade(grades: list[float]) -> float:
    """Return the arithmetic mean of a non-empty grade list."""
    if not grades:
        raise ValueError("Cannot calculate an average without grades.")
    return sum(grades) / len(grades)


def letter_grade(average: float) -> str:
    """Convert a percentage average into a letter classification."""
    if not 0 <= average <= 100:
        raise ValueError("Average must be between 0 and 100.")
    if average >= 80:
        return "A"
    if average >= 70:
        return "B"
    if average >= 60:
        return "C"
    if average >= 50:
        return "D"
    return "E"


def build_report(students: dict[str, list[float]]) -> list[dict[str, object]]:
    """Build a report sorted from highest to lowest average."""
    report = []
    for name, grades in students.items():
        if grades:
            average = average_grade(grades)
            report.append({
                "name": name,
                "count": len(grades),
                "average": average,
                "letter": letter_grade(average),
            })
    return sorted(report, key=lambda item: (-float(item["average"]), str(item["name"]).casefold()))


def main() -> None:
    try:
        students = load_students()
    except ValueError as error:
        print(f"Data error: {error}")
        return

    print("DAY 005 — STUDENT GRADE MANAGEMENT")
    while True:
        print("\n1. Add a grade\n2. View student report\n3. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            name = input("Student name: ")
            raw_grade = input("Grade (0–100): ").strip()
            try:
                grade = float(raw_grade)
                add_grade(students, name, grade)
                save_students(students)
                print("Grade saved.")
            except ValueError as error:
                print(f"Input error: {error}")
            except OSError as error:
                print(f"Could not save data: {error}")
        elif choice == "2":
            report = build_report(students)
            if not report:
                print("No student grades recorded yet.")
            else:
                print("\nSTUDENT REPORT")
                print("-" * 55)
                for item in report:
                    print(
                        f"{item['name']:<22} {item['average']:>6.2f}%  "
                        f"{item['letter']}  ({item['count']} grade(s))"
                    )
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Please choose 1, 2, or 3.")


if __name__ == "__main__":
    main()
