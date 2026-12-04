# Full Name: Martin Angel Padon
# Section: IV-BSIT B
# Activity: P8 - Inheritance and Polymorphism
# Date: December 4, 2026


class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"Hello, my name is {self.name}. I am {self.age} years old.")


class Student(Person):
    def __init__(self, name, age, student_id, course):
        super().__init__(name, age)
        self.student_id = student_id
        self.course = course

    def introduce(self):
        print(
            f"I am student {self.name}, ID {self.student_id}. "
            f"I am taking {self.course}."
        )


class Teacher(Person):
    def __init__(self, name, age, subject, years_experience):
        super().__init__(name, age)
        self.subject = subject
        self.years_experience = years_experience

    def introduce(self):
        print(
            f"I am teacher {self.name}. I teach {self.subject} "
            f"and have {self.years_experience} years of experience."
        )


def main():
    people = [
        Person("Morgan Lee", 35),
        Student("Alex Santos", 20, "2026-001", "BSIT"),
        Teacher("Chris Rivera", 40, "Python Programming", 12)
    ]

    print("===== PERSON INTRODUCTIONS =====")
    for person in people:
        person.introduce()


if __name__ == "__main__":
    main()


# Explanation:
# Inheritance is demonstrated when Student and Teacher receive the common
# attributes name and age, and the introduce() method, from the Person class.
# Both child classes use super().__init__() to initialize the parent attributes.
# Each child class overrides introduce() to provide its own message.
# Polymorphism is shown when different objects are stored in one list and the
# same introduce() method call produces behavior based on each object's class.
