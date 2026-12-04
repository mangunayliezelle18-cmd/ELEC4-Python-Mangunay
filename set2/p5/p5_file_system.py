# Name: Liezelle Mangunay
# Section: IV BSIT-C
# Activity: P5 - Student Information File System
# Date: December 4, 2026

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "students.txt"
DELIMITER = "|"


def load_students(filepath: Path = DATA_FILE) -> list[dict]:
    """Load existing student records from students.txt; return empty list if missing."""
    students = []
    if not filepath.exists():
        return students

    try:
        with open(filepath, "r", encoding="utf-8") as file:
            for line_num, line in enumerate(file, start=1):
                clean_line = line.strip()
                if not clean_line:
                    continue
                parts = clean_line.split(DELIMITER)
                if len(parts) != 4:
                    print(f"Warning: Skipping malformed record on line {line_num}.")
                    continue
                student_id, full_name, course_section, gwa_str = [p.strip() for p in parts]
                try:
                    gwa = float(gwa_str)
                except ValueError:
                    print(f"Warning: Invalid general average on line {line_num}; skipping.")
                    continue

                students.append({
                    "id": student_id,
                    "name": full_name,
                    "section": course_section,
                    "gwa": gwa,
                })
    except OSError as err:
        print(f"Error reading {filepath.name}: {err}")

    return students


def save_students(students: list[dict], filepath: Path = DATA_FILE) -> None:
    """Save all student records to students.txt, one student per line."""
    try:
        with open(filepath, "w", encoding="utf-8") as file:
            for s in students:
                line = f"{s['id']}{DELIMITER}{s['name']}{DELIMITER}{s['section']}{DELIMITER}{s['gwa']:.2f}\n"
                file.write(line)
    except OSError as err:
        print(f"Error saving to {filepath.name}: {err}")


def prompt_gwa() -> float:
    """Prompt until a valid numeric general average (0-100) is entered."""
    while True:
        raw_gwa = input("Enter General Average (0-100): ").strip()
        try:
            gwa = float(raw_gwa)
            if 0 <= gwa <= 100:
                return gwa
            print("General average must be between 0 and 100. Try again.")
        except ValueError:
            print("Invalid input! Please enter a numeric value for general average.")


def add_student(students: list[dict]) -> None:
    """Add a new student record and save to file."""
    student_id = input("Enter Student ID: ").strip()
    if not student_id:
        print("Student ID cannot be empty.")
        return

    for s in students:
        if s["id"].lower() == student_id.lower():
            print(f"A student with ID '{student_id}' already exists.")
            return

    full_name = input("Enter Full Name: ").strip()
    course_section = input("Enter Course/Section: ").strip()
    gwa = prompt_gwa()

    if not full_name or not course_section:
        print("Full Name and Course/Section cannot be empty.")
        return

    students.append({
        "id": student_id,
        "name": full_name,
        "section": course_section,
        "gwa": gwa,
    })
    save_students(students)
    print("Student record added and saved to students.txt.")


def display_all_students(students: list[dict]) -> None:
    """Display all stored student records."""
    if not students:
        print("No student records found.")
        return

    print("\n--- Student Records ---")
    for idx, s in enumerate(students, start=1):
        print(
            f"{idx}. ID: {s['id']} | Name: {s['name']} | "
            f"Course/Section: {s['section']} | GWA: {s['gwa']:.2f}"
        )


def search_student_by_id(students: list[dict]) -> None:
    """Search and display a student record by Student ID."""
    target_id = input("Enter Student ID to search: ").strip()
    for s in students:
        if s["id"].lower() == target_id.lower():
            print("\n--- Record Found ---")
            print(f"Student ID     : {s['id']}")
            print(f"Full Name      : {s['name']}")
            print(f"Course/Section : {s['section']}")
            print(f"General Average: {s['gwa']:.2f}")
            return
    print(f"No student found with ID '{target_id}'.")


def update_student(students: list[dict]) -> None:
    """Update an existing student's details by Student ID and save to file."""
    target_id = input("Enter Student ID to update: ").strip()
    for s in students:
        if s["id"].lower() == target_id.lower():
            print(f"Updating record for {s['name']} (ID: {s['id']}). Leave blank to keep current value.")

            new_name = input(f"New Full Name [{s['name']}]: ").strip()
            new_section = input(f"New Course/Section [{s['section']}]: ").strip()
            new_gwa_raw = input(f"New General Average [{s['gwa']:.2f}]: ").strip()

            if new_name:
                s["name"] = new_name
            if new_section:
                s["section"] = new_section
            if new_gwa_raw:
                try:
                    new_gwa = float(new_gwa_raw)
                    if 0 <= new_gwa <= 100:
                        s["gwa"] = new_gwa
                    else:
                        print("Invalid range (0-100); keeping previous General Average.")
                except ValueError:
                    print("Invalid number format; keeping previous General Average.")

            save_students(students)
            print("Student record updated and saved to students.txt.")
            return

    print(f"No student found with ID '{target_id}'.")


def main() -> None:
    students = load_students()

    while True:
        print("\n=== Student Information File System (P5) ===")
        print("1. Add Student")
        print("2. Display All Students")
        print("3. Search Student by ID")
        print("4. Update Student Information")
        print("5. Exit")

        choice = input("Choose an option (1-5): ").strip()
        if choice == "1":
            add_student(students)
        elif choice == "2":
            display_all_students(students)
        elif choice == "3":
            search_student_by_id(students)
        elif choice == "4":
            update_student(students)
        elif choice == "5":
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid menu choice. Please select from 1 to 5.")


if __name__ == "__main__":
    main()