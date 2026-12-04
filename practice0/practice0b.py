import csv
import re
from pathlib import Path
pandas

def main():
    folder = Path(__file__).resolve().parent
    with (folder / "BME115_survey_2025.csv").open(
        encoding="cp1252", newline=""
    ) as file:
        students = [
            {key: value.strip() for key, value in row.items()}
            for row in csv.DictReader(file, delimiter=";")
            if row["Name"].strip()
        ]
    python_students = [
        student["Name"]
        for student in students
        if re.search(r"\bpython\b", student["Q1 Coding"], re.IGNORECASE)
    ]
    complete_students = [
        student["Name"]
        for student in students
        if all(
            student[question]
            and student[question].casefold() != "no response"
            for question in ("Q1 Coding", "Q2 Why", "Q3 Level")
        )
    ]
    print("Response of the BASIC Part")
    print(f"Number of students registered: {len(students)}")
    print("\nResponse of the MEDIUM Part")
    print("List of student names:")
    for student in students:
        print(f"- {student['Name']}")
    print("\nResponse of the MEDIUM2 Part")
    print(f"Number of students who mentioned 'Python': {len(python_students)}")
    print("List of student names who mentioned 'Python' in Q1 Coding:")
    for name in python_students:
        print(f"- {name}")
    print("\nResponse of the ADVANCED Part")
    print("Students who answered all questions (no 'No response'):")
    for name in complete_students:
        print(f"- {name}")


if __name__ == "__main__":
    main()
