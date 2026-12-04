# Name: Liezelle Mangunay
# Section: IV BSIT-C
# Activity: P7 - Student Management System with Classes
# Date: December 4, 2026


class Subject:
    """Represents a course/subject within the school system."""

    def __init__(self, code: str, title: str, units: int) -> None:
        self.code = code.strip()
        self.title = title.strip()
        self.units = units

    def __str__(self) -> str:
        return f"{self.code} - {self.title} ({self.units} units)"


class Student:
    """Represents a student with a private grade and info-management methods."""

    def __init__(self, student_id: str, full_name: str, subject: Subject, grade: float) -> None:
        self.student_id = student_id.strip()
        self.full_name = full_name.strip()
        self.subject = subject
        self._grade = 0.0
        # Validate initial grade through the controlled method
        if not self.set_grade(grade):
            raise ValueError(f"Invalid initial grade '{grade}' for {self.full_name}. Must be 0-100.")

    def get_grade(self) -> float:
        """Read the private _grade attribute."""
        return self._grade

    def set_grade(self, new_grade: float) -> bool:
        """Update _grade only if it is a valid number between 0 and 100."""
        if isinstance(new_grade, (int, float)) and not isinstance(new_grade, bool):
            if 0 <= new_grade <= 100:
                self._grade = float(new_grade)
                return True
        print(f"[Rejected] Invalid grade '{new_grade}' for {self.full_name}. Grade must be 0 to 100.")
        return False

    def update_info(self, full_name: str | None = None, subject: Subject | None = None, grade: float | None = None) -> None:
        """Update student details and validate grade changes."""
        if full_name and full_name.strip():
            self.full_name = full_name.strip()
        if subject is not None:
            self.subject = subject
        if grade is not None:
            self.set_grade(grade)

    def display_info(self) -> None:
        """Display the student's details."""
        status = "Passed" if self._grade >= 75 else "Needs Improvement"
        print(
            f"  ID: {self.student_id} | Name: {self.full_name} | "
            f"Subject: {self.subject.code} ({self.subject.title}) | "
            f"Grade: {self._grade:.2f} ({status})"
        )


class Section:
    """Represents a class section that manages multiple Student objects."""

    def __init__(self, section_name: str, adviser: str) -> None:
        self.section_name = section_name.strip()
        self.adviser = adviser.strip()
        self.students: list[Student] = []

    def add_student(self, student: Student) -> None:
        """Add a Student object to the section."""
        self.students.append(student)

    def find_student_by_id(self, student_id: str) -> Student | None:
        """Find a student in the section by ID."""
        for student in self.students:
            if student.student_id.lower() == student_id.lower():
                return student
        return None

    def list_students(self) -> None:
        """Display all students enrolled in this section."""
        print(f"\n=== Section: {self.section_name} | Adviser: {self.adviser} ===")
        if not self.students:
            print("  No students in this section.")
            return

        for idx, student in enumerate(self.students, start=1):
            print(f"{idx}.", end=" ")
            student.display_info()


def main() -> None:
    elec4 = Subject("ELEC 4", "Python Programming", 3)
    elec3 = Subject("ELEC 3", "Node.js", 3)

    section_c = Section("IV BSIT-C", "Sir Carl Ferrer")

    # Create at least three Student objects and add them to the Section
    s1 = Student("23551", "Liezelle Mangunay", elec4, 91.5)
    s2 = Student("23552", "Zelle Palma", elec4, 88.0)
    s3 = Student("23553", "Elle Mangunay", elec3, 89.5)

    section_c.add_student(s1)
    section_c.add_student(s2)
    section_c.add_student(s3)

    section_c.list_students()

    print("\n--- Testing Private Grade Getter & Invalid/Valid Updates ---")
    print(f"Current grade of {s2.full_name}: {s2.get_grade():.2f}")
    s2.set_grade(150)      # Rejected: out of range
    s2.set_grade("invalid")  # Rejected: non-numeric
    s2.set_grade(93.0)     # Accepted

    print("\n--- Updating Student Information ---")
    s3.update_info(full_name="Liezelle Mangunay", subject=elec4, grade=92.5)

    print("\n--- Final List of Students in Section ---")
    section_c.list_students()


if __name__ == "__main__":
    main()