from abc import ABC, abstractmethod
from datetime import datetime


class Person(ABC):
    def __init__(self, name, email):
        self.name = name
        self.email = email

    @abstractmethod
    def get_role(self):
        pass


class Student(Person):
    total_students = 0

    def __init__(self, student_id, name, email, phone, course, created_at=None):
        super().__init__(name, email)
        self.student_id = student_id
        self.phone = phone
        self.course = course
        self.created_at = created_at or datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.internships = []
        self.attendance = {}
        self.__marks = {}
        Student.total_students += 1

    def get_role(self):
        return "Student"

    def add_marks(self, subject, score):
        self.__marks[subject] = score

    def get_marks(self):
        return self.__marks

    def get_total_marks(self):
        return sum(self.__marks.values())

    def get_percentage(self):
        if not self.__marks:
            return 0.0
        return round(sum(self.__marks.values()) / len(self.__marks), 2)

    def get_grade(self):
        if not self.__marks:
            return "N/A"
        percentage = self.get_percentage()
        if percentage >= 90:
            return "A+"
        elif percentage >= 80:
            return "A"
        elif percentage >= 70:
            return "B"
        elif percentage >= 60:
            return "C"
        elif percentage >= 40:
            return "D"
        else:
            return "F"

    def mark_attendance(self, date_text, status):
        self.attendance[date_text] = status

    def get_attendance_summary(self):
        total = len(self.attendance)
        present = sum(1 for status in self.attendance.values() if status == "P")
        absent = total - present
        percent = round((present / total) * 100, 2) if total > 0 else 0.0
        return present, absent, total, percent

    def register_internship(self, domain, company, duration):
        self.internships.append({
            "domain": domain,
            "company": company,
            "duration": duration,
            "registered_on": datetime.now().strftime("%Y-%m-%d")
        })

    def to_dict(self):
        return {
            "student_id": self.student_id,
            "name": self.name,
            "email": self.email,
            "phone": self.phone,
            "course": self.course,
            "created_at": self.created_at,
            "internships": self.internships,
            "attendance": self.attendance,
            "marks": self.__marks
        }

    @classmethod
    def from_dict(cls, data):
        student = cls(
            data["student_id"],
            data["name"],
            data["email"],
            data["phone"],
            data["course"],
            data.get("created_at")
        )
        student.internships = data.get("internships", [])
        student.attendance = data.get("attendance", {})
        for subject, score in data.get("marks", {}).items():
            student.add_marks(subject, score)
        return student


class InternStudent(Student):
    def get_role(self):
        return "Intern Student"
