names = []


def add_name():
    name = input("Enter student name: ").strip()
    if name == "":
        print("Name cannot be empty")
        return
    names.append(name)
    print(name, "added")


def view_names():
    if not names:
        print("List is empty")
        return
    for i, name in enumerate(names, start=1):
        print(i, ".", name)


def search_name():
    target = input("Enter name to search: ").strip().lower()
    for name in names:
        if name.lower() == target:
            print(name, "found in list")
            return
    print("Name not found")


def remove_name():
    target = input("Enter name to remove: ").strip()
    if target in names:
        names.remove(target)
        print(target, "removed")
    else:
        print("Name not found")


def show_menu():
    print("\n--- Simple Student Menu ---")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Remove Student")
    print("5. Exit")


def main():
    while True:
        show_menu()
        choice = input("Enter choice: ").strip()

        match choice:
            case "1":
                add_name()
            case "2":
                view_names()
            case "3":
                search_name()
            case "4":
                remove_name()
            case "5":
                print("Goodbye")
                break
            case _:
                print("Invalid choice")


main()
