# Name: Liezelle Mangunay
# Section: IV BSIT-C
# Activity: P8 - Inheritance and Polymorphism
# Date: December 4, 2026


class Person:
    """Base class representing a member of the school community."""

    def __init__(self, name: str, person_id: str) -> None:
        self.name = name.strip()
        self.person_id = person_id.strip()

    def get_role_summary(self) -> str:
        """Return a summary of the person's role (overridden by subclasses)."""
        return f"Person: {self.name} (ID: {self.person_id})"

    def display_profile(self) -> None:
        """Display the person's profile using polymorphic role summary."""
        print(f"  - {self.get_role_summary()}")


class Student(Person):
    """Subclass of Person representing a student."""

    def __init__(self, name: str, person_id: str, course_section: str, gwa: float) -> None:
        super().__init__(name, person_id)
        self.course_section = course_section.strip()
        self.gwa = gwa

    def get_role_summary(self) -> str:
        """Override base method to provide student-specific details."""
        return (
            f"Student: {self.name} (ID: {self.person_id}) | "
            f"Section: {self.course_section} | GWA: {self.gwa:.2f}"
        )


class Instructor(Person):
    """Subclass of Person representing a faculty instructor."""

    def __init__(self, name: str, person_id: str, department: str, subject_handled: str) -> None:
        super().__init__(name, person_id)
        self.department = department.strip()
        self.subject_handled = subject_handled.strip()

    def get_role_summary(self) -> str:
        """Override base method to provide instructor-specific details."""
        return (
            f"Instructor: {self.name} (ID: {self.person_id}) | "
            f"Department: {self.department} | Subject: {self.subject_handled}"
        )


def print_school_roster(members: list[Person]) -> None:
    """Demonstrate polymorphism by calling the same method across mixed Person objects."""
    print("\n=== School Roster (Polymorphic Output) ===")
    for member in members:
        member.display_profile()


def main() -> None:
    # Create instances of base class and subclasses
    p1 = Person("Arlene Mangunay", "PER-001")
    s1 = Student("Liezelle Mangunay", "23551", "IV BSIT-C", 91.50)
    s2 = Student("Jubelle Kate Prias", "23552", "IV BSIT-C", 89.25)
    t1 = Instructor("Sir Carl Ferrer", "FAC-101", "BSIT Faculty", "Python & Node.js")
    t2 = Instructor("Ma'am Carla Carmela Ramos", "FAC-102", "BSIT Faculty", "Capstone")

    roster: list[Person] = [p1, s1, s2, t1, t2]
    print_school_roster(roster)


if __name__ == "__main__":
    main()