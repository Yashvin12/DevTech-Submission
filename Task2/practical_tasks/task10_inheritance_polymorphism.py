from abc import ABC, abstractmethod


class Person(ABC):
    def __init__(self, name, email):
        self.name = name
        self.email = email

    @abstractmethod
    def show_role(self):
        pass


class Student(Person):
    def __init__(self, name, email, course):
        super().__init__(name, email)
        self.course = course

    def show_role(self):
        print(self.name, "is a Student enrolled in", self.course)


class Mentor(Person):
    def __init__(self, name, email, subject):
        super().__init__(name, email)
        self.subject = subject

    def show_role(self):
        print(self.name, "is a Mentor teaching", self.subject)


people = [
    Student("Amit", "amit@example.com", "Full Stack Development"),
    Mentor("Priya", "priya@example.com", "Python Programming")
]

for person in people:
    person.show_role()
