import csv
from pathlib import Path

DATA_FILE = Path(__file__).with_name("student.txt")


def load_students():
    """Load student records from the CSV-formatted text file."""
    if not DATA_FILE.exists():
        DATA_FILE.touch()
    with DATA_FILE.open("r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file, fieldnames=["name", "age", "grade"]))


def save_students(students):
    """Save all student records to the data file."""
    with DATA_FILE.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["name", "age", "grade"])
        writer.writerows(students)


def view_student_details():
    students = load_students()
    if not students:
        print("No student records found.")
        return
    print("\nSTUDENT RECORDS")
    print("-" * 40)
    for student in students:
        print(f"Name: {student['name']} | Age: {student['age']} | Grade: {student['grade']}")


def add_student():
    name = input("Enter student's name: ").strip()
    age = input("Enter student's age: ").strip()
    grade = input("Enter student's grade: ").strip()
    if not name or not age.isdigit() or not grade:
        print("Please enter a name, a valid whole-number age, and a grade.")
        return
    students = load_students()
    students.append({"name": name, "age": age, "grade": grade})
    save_students(students)
    print("Student added successfully.")


def remove_student():
    target = input("Enter the student's name to remove: ").strip().casefold()
    students = load_students()
    remaining = [student for student in students if student["name"].casefold() != target]
    if len(remaining) == len(students):
        print("Student not found.")
        return
    save_students(remaining)
    print("Student record(s) removed successfully.")


def edit_student():
    target = input("Enter the student's current name: ").strip().casefold()
    students = load_students()
    for student in students:
        if student["name"].casefold() == target:
            name = input("Enter updated name: ").strip()
            age = input("Enter updated age: ").strip()
            grade = input("Enter updated grade: ").strip()
            if not name or not age.isdigit() or not grade:
                print("Invalid details. No changes were saved.")
                return
            student.update({"name": name, "age": age, "grade": grade})
            save_students(students)
            print("Student record updated successfully.")
            return
    print("Student not found.")


def main():
    actions = {
        "1": view_student_details,
        "2": add_student,
        "3": remove_student,
        "4": edit_student,
    }
    while True:
        print("\n" + "=" * 12 + " STUDENT PORTAL " + "=" * 12)
        print("1. View student records\n2. Add a student\n3. Remove a student")
        print("4. Edit a student\n5. Exit")
        choice = input("Choose an option (1-5): ").strip()
        if choice == "5":
            print("Goodbye!")
            break
        action = actions.get(choice)
        if action:
            action()
        else:
            print("Invalid choice. Please select a number from 1 to 5.")


if __name__ == "__main__":
    main()
