# Full Name: Martin Angel Padon
# Section: IV-BSIT B
# Activity: P7 - Student Management System with Classes
# Date: December 4, 2026


class Subject:
    def __init__(self, subject_code, subject_name):
        self.subject_code = subject_code
        self.subject_name = subject_name

    def display(self):
        return f"{self.subject_code} - {self.subject_name}"


class Student:
    def __init__(self, student_id, name, course, grade):
        self.student_id = student_id
        self.name = name
        self.course = course
        self.__grade = None
        self.set_grade(grade)

    def get_grade(self):
        return self.__grade

    def set_grade(self, grade):
        if not isinstance(grade, (int, float)) or not 0 <= grade <= 100:
            print("Invalid grade. Grade must be from 0 to 100.")
            return False
        self.__grade = float(grade)
        return True

    def update_information(self, name=None, course=None, grade=None):
        if name:
            self.name = name
        if course:
            self.course = course
        if grade is not None:
            self.set_grade(grade)

    def display(self):
        print(f"ID: {self.student_id}")
        print(f"Name: {self.name}")
        print(f"Course: {self.course}")
        print(f"Grade: {self.get_grade():.2f}")
        print("-" * 30)


class Section:
    def __init__(self, section_name, subject):
        self.section_name = section_name
        self.subject = subject
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def list_students(self):
        print(f"SECTION: {self.section_name}")
        print(f"SUBJECT: {self.subject.display()}")
        print("=" * 30)
        for student in self.students:
            student.display()
        print(f"Total students: {len(self.students)}")


def main():
    programming = Subject("ELEC4", "Python Programming")
    section = Section("IV-BSIT B", programming)

    student1 = Student("2026-001", "Alex Santos", "BSIT", 88)
    student2 = Student("2026-002", "Jamie Cruz", "BSIT", 91)
    student3 = Student("2026-003", "Taylor Reyes", "BSIT", 85)

    section.add_student(student1)
    section.add_student(student2)
    section.add_student(student3)

    print("Updating Jamie Cruz's information...")
    student2.update_information(name="Jamie D. Cruz", grade=94)

    print("\nTrying to set an invalid grade...")
    student1.set_grade(120)

    print()
    section.list_students()


if __name__ == "__main__":
    main()
