class Student:
    def student_register(self, name, email, id, courses):
        self.name = name,
        self.email = email,
        self.id = id,
        self.courses = courses

    def view_student(self):
        return f"Name: {self.name}, Email: {self.email}, ID: {self.id}, Courses: {self.courses}"


    def delete_student(self):
        del self.name
        del self.email
        del self.id
        del self.courses

    def update_student(self, name=None, email=None, id=None, courses=None):
        if name:
            self.name = name
        if email:
            self.email = email
        if id:
            self.id = id
        if courses:
            self.courses = courses

    def internship_registration(self, internship_name, internship_dur):
        self.internship_name = internship_name
        self.internship_dur = internship_dur

    def view_internship(self):
        return f"Internship Name: {self.internship_name}, Internship Duration: {self.internship_dur}"

    def attendance(self, date, status):
        self.date = date
        self.status = status
        return f"Date: {self.date}, Status: {self.status}"

    def view_attendance(self):
        return f"Date: {self.date}, Status: {self.status}"

    def marks(self, subject, marks):
        self.subject = subject
        self.marks = marks
        return f"Subject: {self.subject}, Marks: {self.marks}"

    def search_id(self, id):
        if self.id ==id :
            return self.id

    def menu(self):
        print("1. Register Student")
        print("2. View Student")
        print("3. Delete Student")
        print("4. Update Student")
        print("5. Register Internship")
        print("6. View Internship")
        print("7. Attendance")
        print("8. View Attendance")
        print("9. Marks")
        print("10. Search ID")
        return input("Enter your choice: ")


s1 = Student()
print(s1.student_register("Yashvin", "yashvin@gmail.com", "1", "Ai"))
print(s1.delete_student())
print(s1.update_student(name="Yashvin", email="yashvin@gmail.com", id="1", courses="Ai"))
print(s1.view_student())