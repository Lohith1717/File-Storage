FILE_NAME = "students.txt"

def add_student():
    roll = input("Roll No: ")
    name = input("Name: ")
    marks = input("Marks: ")

    with open(FILE_NAME, "a") as f:
        f.write(f"{roll},{name},{marks}\n")

    print(" Record Added")

def view_students():
    try:
        with open(FILE_NAME, "r") as f:
            records = f.readlines()

        if not records:
            print("No records found")
            return

        print("\nRoll\tName\tMarks")
        print("----------------------")

        for line in records:
            r, n, m = line.strip().split(",")
            print(r, n, m)

    except FileNotFoundError:
        print("File not found")

def search_student():
    roll_search = input("Enter Roll to search: ")

    found = False
    with open(FILE_NAME, "r") as f:
        for line in f:
            r, n, m = line.strip().split(",")

            if r == roll_search:
                print("Found →", r, n, m)
                found = True

    if not found:
        print("Student not found")

def update_student():
    roll_update = input("Enter Roll to update: ")

    lines = []
    updated = False

    with open(FILE_NAME, "r") as f:
        lines = f.readlines()

    with open(FILE_NAME, "w") as f:
        for line in lines:
            r, n, m = line.strip().split(",")

            if r == roll_update:
                name = input("New Name: ")
                marks = input("New Marks: ")
                f.write(f"{r},{name},{marks}\n")
                updated = True
            else:
                f.write(line)

    if updated:
        print("Updated successfully")
    else:
        print("Student not found")

def delete_student():
    roll_delete = input("Enter Roll to delete: ")

    lines = []
    deleted = False

    with open(FILE_NAME, "r") as f:
        lines = f.readlines()

    with open(FILE_NAME, "w") as f:
        for line in lines:
            r, n, m = line.strip().split(",")

            if r != roll_delete:
                f.write(line)
            else:
                deleted = True

    if deleted:
        print(" Deleted successfully")
    else:
        print("Student not found")

while True:
    print("\n===== Student Record System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        update_student()

    elif choice == "5":
        delete_student()

    elif choice == "6":
        break

    else:
        print("Invalid choice")