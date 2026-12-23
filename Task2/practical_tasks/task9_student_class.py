class Student:
    college_name = "DevTech Institute"

    def __init__(self, student_id, name, course, marks):
        self.student_id = student_id
        self.name = name
        self.course = course
        self.__marks = marks

    def get_marks(self):
        return self.__marks

    def set_marks(self, marks):
        if 0 <= marks <= 100:
            self.__marks = marks
        else:
            print("Marks must be between 0 and 100")

    def get_grade(self):
        if self.__marks >= 90:
            return "A+"
        elif self.__marks >= 75:
            return "A"
        elif self.__marks >= 60:
            return "B"
        elif self.__marks >= 40:
            return "C"
        else:
            return "F"

    def display(self):
        print("College:", Student.college_name)
        print("ID:", self.student_id)
        print("Name:", self.name)
        print("Course:", self.course)
        print("Marks:", self.__marks)
        print("Grade:", self.get_grade())


s1 = Student("S101", "Karan", "Python", 84)
s2 = Student("S102", "Neha", "Web Development", 92)

s1.display()
print()
s2.display()
print()
s1.set_marks(91)
print("Updated marks for", s1.name, ":", s1.get_marks())
print("Updated grade for", s1.name, ":", s1.get_grade())
