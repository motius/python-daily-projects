# Day 005 — Student Grade Management System

**Tutor and Writer: Ignatius**

## Purpose
A command-line application for recording student marks, calculating averages, assigning letter grades, and producing a ranked class report.

## Features
- Add multiple marks for each student.
- Treat names case-insensitively to avoid duplicate records.
- Validate names and marks from 0 to 100.
- Calculate averages and assign letter grades.
- Sort the report from highest average to lowest.
- Save records in a local JSON file so they remain available after the program closes.
- Includes automated unit tests.

## Grade scale
| Average | Grade |
|---:|:---:|
| 80–100 | A |
| 70–79.99 | B |
| 60–69.99 | C |
| 50–59.99 | D |
| Below 50 | E |

This is a practice grading scale, not an official institution's grading policy.

## Requirements
- Python 3.10 or newer
- No external packages

## Setup and run
Open a terminal in this folder:

```bash
python main.py
```

The application creates `students.json` in this folder when the first grade is saved. Keep that file if you want to retain your records.

## Example usage
```text
DAY 005 — STUDENT GRADE MANAGEMENT

1. Add a grade
2. View student report
3. Exit
Choose an option: 1
Student name: Amina
Grade (0–100): 85
Grade saved.

Choose an option: 2

STUDENT REPORT
-------------------------------------------------------
Amina                   85.00%  A  (1 grade(s))
```

## Run the tests
```bash
python -m unittest -v
```

## Learning objectives
- Use dictionaries to group related records.
- Use lists to store multiple marks.
- Write functions that validate and transform data.
- Calculate averages and classify results.
- Sort structured records with a custom key.
- Read and write JSON for persistent storage.
- Write unit tests, including temporary-file tests.

## Practice challenges
1. Add a menu option to remove a student's grade.
2. Add a class-wide average and highest/lowest performer summary.
3. Export the report to CSV.
4. Add a configurable grading scale rather than hard-coding the boundaries.
