available_courses = ("Python", "Java", "Web Development", "Data Science")
students = [
    {"id": 1, "name": "Aman", "course": "Python"},
    {"id": 2, "name": "Riya", "course": "Web Development"}
]

while True:
    print("\n1. Create Student")
    print("2. View Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Show Summary")
    print("6. Exit")

    choice = input("Enter choice: ").strip()

    match choice:
        case "1":
            sid = int(input("Enter ID: "))
            name = input("Enter Name: ").strip()
            print("Courses:", available_courses)
            course = input("Enter Course: ").strip()
            students.append({"id": sid, "name": name, "course": course})
            print("Student added")

        case "2":
            if not students:
                print("No records found")
            else:
                for s in students:
                    print("ID:", s.get("id"), "| Name:", s.get("name"), "| Course:", s.get("course"))

        case "3":
            sid = int(input("Enter ID to update: "))
            found = False
            for s in students:
                if s["id"] == sid:
                    new_name = input("Enter new name: ").strip()
                    new_course = input("Enter new course: ").strip()
                    s.update({"name": new_name, "course": new_course})
                    print("Student updated")
                    found = True
                    break
            if not found:
                print("Student not found")

        case "4":
            sid = int(input("Enter ID to delete: "))
            for i in range(len(students)):
                if students[i]["id"] == sid:
                    students.pop(i)
                    print("Student deleted")
                    break
            else:
                print("Student not found")

        case "5":
            names = [s["name"] for s in students]
            enrolled_courses = {s["course"] for s in students}
            id_map = {s["id"]: s["name"] for s in students}
            all_course_set = set(available_courses)
            print("Names:", names)
            print("Enrolled courses:", enrolled_courses)
            print("Remaining courses:", all_course_set - enrolled_courses)
            print("ID to Name map:", id_map)

        case "6":
            print("Exiting")
            break

        case _:
            print("Invalid choice")
