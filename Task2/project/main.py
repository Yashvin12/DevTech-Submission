from datetime import datetime
from models import Student, InternStudent
from storage import load_students, save_students, append_log, student_generator
from validators import is_valid_id, is_valid_email, is_valid_phone, is_valid_date


def find_student(students, student_id):
    for student in student_generator(students):
        if student.student_id.lower() == student_id.lower():
            return student
    return None


def print_student(student):
    print("\n------------------------------")
    print("ID:", student.student_id)
    print("Role:", student.get_role())
    print("Name:", student.name)
    print("Email:", student.email)
    print("Phone:", student.phone)
    print("Course:", student.course)
    print("Registered On:", student.created_at)

    if student.internships:
        print("Internships:")
        for item in student.internships:
            print("  -", item["domain"], "at", item["company"], f"({item['duration']})")
    else:
        print("Internships: None")

    present, absent, total, percent = student.get_attendance_summary()
    print(f"Attendance: {present}/{total} Present, {absent} Absent ({percent}%)")

    marks = student.get_marks()
    if marks:
        print("Marks:")
        for subject, score in marks.items():
            print(f"  - {subject}: {score}")
        print("Percentage:", student.get_percentage(), "%")
        print("Grade:", student.get_grade())
    else:
        print("Marks: Not added yet")


def register_student(students):
    student_id = input("Enter Student ID (letters/numbers): ").strip().upper()
    if not is_valid_id(student_id):
        print("Invalid Student ID")
        return
    if find_student(students, student_id):
        print("Student ID already exists")
        return

    name = input("Enter Name: ").strip()
    if not name:
        print("Name cannot be empty")
        return

    email = input("Enter Email: ").strip()
    if not is_valid_email(email):
        print("Invalid email format")
        return

    phone = input("Enter 10-digit Phone: ").strip()
    if not is_valid_phone(phone):
        print("Invalid phone number")
        return

    course = input("Enter Course: ").strip()
    if not course:
        print("Course cannot be empty")
        return

    student = Student(student_id, name, email, phone, course)
    students.append(student)
    save_students(students)
    append_log(f"Registered student {student_id} - {name}")
    print("Student registered successfully")


def view_students(students):
    if not students:
        print("No students found")
        return
    for student in student_generator(students):
        print_student(student)


def search_student(students):
    student_id = input("Enter Student ID to search: ").strip()
    student = find_student(students, student_id)
    if student:
        print_student(student)
    else:
        print("Student not found")


def update_student(students):
    student_id = input("Enter Student ID to update: ").strip()
    student = find_student(students, student_id)
    if not student:
        print("Student not found")
        return

    print("Leave blank to keep existing value")
    name = input(f"New Name ({student.name}): ").strip()
    email = input(f"New Email ({student.email}): ").strip()
    phone = input(f"New Phone ({student.phone}): ").strip()
    course = input(f"New Course ({student.course}): ").strip()

    if name:
        student.name = name
    if email:
        if not is_valid_email(email):
            print("Invalid email, update cancelled")
            return
        student.email = email
    if phone:
        if not is_valid_phone(phone):
            print("Invalid phone, update cancelled")
            return
        student.phone = phone
    if course:
        student.course = course

    save_students(students)
    append_log(f"Updated student {student.student_id}")
    print("Student updated successfully")


def delete_student(students):
    student_id = input("Enter Student ID to delete: ").strip()
    student = find_student(students, student_id)
    if not student:
        print("Student not found")
        return

    confirm = input(f"Delete {student.name}? (y/n): ").strip().lower()
    if confirm == "y":
        students.remove(student)
        save_students(students)
        append_log(f"Deleted student {student.student_id}")
        print("Student deleted successfully")
    else:
        print("Delete cancelled")


def register_internship(students):
    student_id = input("Enter Student ID: ").strip()
    student = find_student(students, student_id)
    if not student:
        print("Student not found")
        return

    domain = input("Enter Internship Domain: ").strip()
    company = input("Enter Company Name: ").strip()
    duration = input("Enter Duration (e.g. 3 months): ").strip()

    if not domain or not company or not duration:
        print("All fields are required")
        return

    student.register_internship(domain, company, duration)
    if not isinstance(student, InternStudent):
        index = students.index(student)
        students[index] = InternStudent.from_dict(student.to_dict())

    save_students(students)
    append_log(f"Internship added for {student.student_id} - {domain}")
    print("Internship registered successfully")


def manage_attendance(students):
    student_id = input("Enter Student ID: ").strip()
    student = find_student(students, student_id)
    if not student:
        print("Student not found")
        return

    print("1. Mark Attendance")
    print("2. View Attendance Records")
    option = input("Enter option: ").strip()

    if option == "1":
        today = datetime.now().strftime("%Y-%m-%d")
        date_text = input(f"Enter Date YYYY-MM-DD (default {today}): ").strip()
        if not date_text:
            date_text = today
        if not is_valid_date(date_text):
            print("Invalid date format")
            return
        status = input("Enter Status (P/A): ").strip().upper()
        if status not in ("P", "A"):
            print("Status must be P or A")
            return
        student.mark_attendance(date_text, status)
        save_students(students)
        append_log(f"Attendance marked for {student.student_id} on {date_text}: {status}")
        print("Attendance saved")
    elif option == "2":
        if not student.attendance:
            print("No attendance records")
            return
        for date_text, status in student.attendance.items():
            label = "Present" if status == "P" else "Absent"
            print(date_text, "-", label)
        present, absent, total, percent = student.get_attendance_summary()
        print(f"Summary: {present}/{total} Present, {absent} Absent ({percent}%)")
    else:
        print("Invalid option")


def manage_marks(students):
    student_id = input("Enter Student ID: ").strip()
    student = find_student(students, student_id)
    if not student:
        print("Student not found")
        return

    print("1. Add or Update Marks")
    print("2. View Performance Report")
    option = input("Enter option: ").strip()

    if option == "1":
        subject = input("Enter Subject Name: ").strip()
        if not subject:
            print("Subject cannot be empty")
            return
        try:
            score = float(input("Enter Marks (0-100): "))
        except ValueError:
            print("Please enter a valid number")
            return
        if score < 0 or score > 100:
            print("Marks must be between 0 and 100")
            return
        student.add_marks(subject, score)
        save_students(students)
        append_log(f"Marks updated for {student.student_id} - {subject}: {score}")
        print("Marks saved")
    elif option == "2":
        marks = student.get_marks()
        if not marks:
            print("No marks recorded yet")
            return
        for subject, score in marks.items():
            print(subject, ":", score)
        print("Total:", student.get_total_marks())
        print("Percentage:", student.get_percentage(), "%")
        print("Grade:", student.get_grade())
    else:
        print("Invalid option")


def show_summary(students):
    if not students:
        print("No data available")
        return

    courses = {s.course for s in students}
    intern_names = [s.name for s in students if s.internships]
    result_map = {
        s.student_id: ("Pass" if s.get_percentage() >= 40 else "Fail")
        for s in students if s.get_marks()
    }
    scored_students = [s for s in students if s.get_marks()]

    print("\n--- Overall Summary ---")
    print("Total Students:", len(students))
    print("Courses:", courses)
    print("Students with Internships:", intern_names if intern_names else "None")

    if scored_students:
        top_student = max(scored_students, key=lambda s: s.get_percentage())
        avg_percent = round(
            sum(s.get_percentage() for s in scored_students) / len(scored_students), 2
        )
        print("Average Percentage:", avg_percent, "%")
        print("Top Performer:", top_student.name, f"({top_student.get_percentage()}%)")
        print("Result Status:", result_map)
    else:
        print("No marks added for summary yet")


def show_menu():
    print("\n=== Student & Internship Management System ===")
    print("1. Student Registration")
    print("2. View All Student Details")
    print("3. Search Student by ID")
    print("4. Update Student Information")
    print("5. Delete Student Record")
    print("6. Internship Program Registration")
    print("7. Attendance Management")
    print("8. Marks and Performance Management")
    print("9. Overall Summary")
    print("10. Exit")


def main():
    students = load_students()

    while True:
        show_menu()
        choice = input("Enter your choice: ").strip()

        match choice:
            case "1":
                register_student(students)
            case "2":
                view_students(students)
            case "3":
                search_student(students)
            case "4":
                update_student(students)
            case "5":
                delete_student(students)
            case "6":
                register_internship(students)
            case "7":
                manage_attendance(students)
            case "8":
                manage_marks(students)
            case "9":
                show_summary(students)
            case "10":
                print("Exiting program")
                break
            case _:
                print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
