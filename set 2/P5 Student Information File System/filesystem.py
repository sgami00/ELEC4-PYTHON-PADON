
# Full Name: Martin Angel Padon
# Section: IV-BSIT B
# Activity: P5 - Student Information File System
# Date: December 4, 2026

from pathlib import Path

DATA_FILE = Path(__file__).with_name("students.txt")


# LOAD EXISTING STUDENT RECORDS
def load_records():
    records = []

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            for line in file:
                parts = line.strip().split("|")

                if len(parts) == 4:
                    student_id, name, course_section, average = parts

                    try:
                        records.append({
                            "id": student_id,
                            "name": name,
                            "course_section": course_section,
                            "average": float(average)
                        })
                    except ValueError:
                        print("Skipping invalid student record.")

    except FileNotFoundError:
        print("No existing records found. Starting with an empty list.")

    return records


# SAVE STUDENT RECORDS
def save_records(records):
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        for record in records:
            file.write(
                f'{record["id"]}|{record["name"]}|'
                f'{record["course_section"]}|{record["average"]:.2f}\n'
            )


# GET VALID GENERAL AVERAGE
def get_average():
    while True:
        try:
            average = float(input("General average (0-100): "))

            if 0 <= average <= 100:
                return average

            print("Average must be between 0 and 100.")

        except ValueError:
            print("Invalid input. Please enter a number.")


# ADD STUDENT
def add_student(records):
    student_id = input("Student ID: ").strip()

    if not student_id:
        print("Student ID cannot be empty.")
        return

    if any(
        record["id"].casefold() == student_id.casefold()
        for record in records
    ):
        print("Student ID already exists.")
        return

    name = input("Full name: ").strip()
    course_section = input("Course/Section: ").strip()

    if not name or not course_section:
        print("Name and course/section cannot be empty.")
        return

    average = get_average()

    records.append({
        "id": student_id,
        "name": name,
        "course_section": course_section,
        "average": average
    })

    save_records(records)
    print("Student record successfully added!")


# DISPLAY ALL STUDENTS
def display_students(records):
    if not records:
        print("No student records found.")
        return

    print("\n========== STUDENT RECORDS ==========")

    for record in records:
        print(f"Student ID: {record['id']}")
        print(f"Full Name: {record['name']}")
        print(f"Course/Section: {record['course_section']}")
        print(f"General Average: {record['average']:.2f}")
        print("-------------------------------------")

    print(f"Total Students: {len(records)}")


# SEARCH STUDENT BY ID
def search_student(records):
    student_id = input("Enter Student ID: ").strip()

    for record in records:
        if record["id"].casefold() == student_id.casefold():
            print("\nStudent Found!")
            print(f"Student ID: {record['id']}")
            print(f"Full Name: {record['name']}")
            print(f"Course/Section: {record['course_section']}")
            print(f"General Average: {record['average']:.2f}")
            return

    print("Student not found.")


# UPDATE STUDENT INFORMATION
def update_student(records):
    student_id = input("Enter Student ID to update: ").strip()

    for record in records:
        if record["id"].casefold() == student_id.casefold():

            print("\nCurrent Student Information:")
            print(f"Name: {record['name']}")
            print(f"Course/Section: {record['course_section']}")
            print(f"Average: {record['average']:.2f}")

            new_name = input("New Full Name (Enter to keep current): ").strip()
            new_course = input("New Course/Section (Enter to keep current): ").strip()

            if new_name:
                record["name"] = new_name

            if new_course:
                record["course_section"] = new_course

            change_average = input("Update average? (y/n): ").strip().lower()

            if change_average == "y":
                record["average"] = get_average()

            save_records(records)
            print("Student information successfully updated!")
            return

    print("Student ID not found.")


# MAIN PROGRAM
def main():
    records = load_records()

    while True:
        print("\n====================================")
        print("    STUDENT INFORMATION FILE SYSTEM")
        print("====================================")
        print("1. Add Student")
        print("2. Display All Students")
        print("3. Search Student by ID")
        print("4. Update Student Information")
        print("5. Exit")
        print("====================================")

        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            add_student(records)

        elif choice == "2":
            display_students(records)

        elif choice == "3":
            search_student(records)

        elif choice == "4":
            update_student(records)

        elif choice == "5":
            print("Thank you for using the Student Information File System!")
            break

        else:
            print("Invalid choice. Please select 1-5.")


if __name__ == "__main__":
    main()
