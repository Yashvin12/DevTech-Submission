import os

FILE_PATH = os.path.join(os.path.dirname(__file__), "students.txt")


def write_records():
    sid = input("Enter Student ID: ").strip()
    name = input("Enter Name: ").strip()
    course = input("Enter Course: ").strip()
    with open(FILE_PATH, "w") as f:
        f.write(f"{sid},{name},{course}\n")
    print("Record written to file")


def append_record():
    sid = input("Enter Student ID: ").strip()
    name = input("Enter Name: ").strip()
    course = input("Enter Course: ").strip()
    with open(FILE_PATH, "a") as f:
        f.write(f"{sid},{name},{course}\n")
    print("Record appended to file")


def read_records():
    if not os.path.exists(FILE_PATH):
        print("No file found yet")
        return
    with open(FILE_PATH, "r") as f:
        lines = f.readlines()
    if not lines:
        print("File is empty")
        return
    print("\nStored Student Records:")
    for line in lines:
        parts = line.strip().split(",")
        if len(parts) == 3:
            print("ID:", parts[0], "| Name:", parts[1], "| Course:", parts[2])


while True:
    print("\n1. Write new record (overwrite)")
    print("2. Append record")
    print("3. Read records")
    print("4. Exit")

    choice = input("Enter choice: ").strip()
    if choice == "1":
        write_records()
    elif choice == "2":
        append_record()
    elif choice == "3":
        read_records()
    elif choice == "4":
        break
    else:
        print("Invalid choice")
