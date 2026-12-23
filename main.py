import json

FILE_NAME = "students.json"


# ---------- File handling ----------
def load_data():
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("File is damaged. Fix students.json and run again.")
        raise SystemExit


def save_data(students):
    with open(FILE_NAME, "w") as file:
        json.dump(students, file, indent=4)


# ---------- Helper functions ----------
def get_number(message):
    while True:
        try:
            return int(input(message))
        except ValueError:
            print("Please type a number.")


def find_student(students, student_id):
    for student in students:
        if student["id"] == student_id:
            return student
    return None


def show(student):
    print(f'ID: {student["id"]} | Name: {student["name"]} | '
          f'Course: {student["course"]} | Mark: {student["mark"]}')


# ---------- CRUD functions ----------
def add_student(students):
    student_id = get_number("Enter ID: ")
    if find_student(students, student_id):
        print("This ID already exists.")
        return
    name = input("Enter name: ")
    course = input("Enter course: ")
    mark = get_number("Enter mark: ")
    students.append({"id": student_id, "name": name,
                     "course": course, "mark": mark})
    save_data(students)
    print("Student added.")


def view_students(students):
    if not students:
        print("No records.")
        return
    # lambda: sort by mark, highest first
    for student in sorted(students, key=lambda s: s["mark"], reverse=True):
        show(student)


def search_student(students):
    student = find_student(students, get_number("Enter ID: "))
    if student:
        show(student)
    else:
        print("Student not found.")


def update_student(students):
    student = find_student(students, get_number("Enter ID: "))
    if not student:
        print("Student not found.")
        return
    student["name"] = input("New name: ")
    student["course"] = input("New course: ")
    student["mark"] = get_number("New mark: ")
    save_data(students)
    print("Student updated.")


def delete_student(students):
    student = find_student(students, get_number("Enter ID: "))
    if not student:
        print("Student not found.")
        return
    students.remove(student)
    save_data(students)
    print("Student deleted.")


def show_passed(students):
    # list comprehension
    passed = [s for s in students if s["mark"] >= 50]
    if not passed:
        print("No passed students.")
    for student in passed:
        show(student)


# ---------- Menu ----------
def main():
    students = load_data()
    actions = {"1": add_student, "2": view_students, "3": search_student,
               "4": update_student, "5": delete_student, "6": show_passed}
    while True:
        print("\n1.Add 2.View 3.Search 4.Update 5.Delete 6.Passed 7.Exit")
        choice = input("Choose: ")
        if choice == "7":
            break
        if choice not in actions:
            print("Wrong choice.")
            continue
        try:
            actions[choice](students)
        except OSError as error:
            print("Could not save the file:", error)
        finally:
            print("-" * 30)


if __name__ == "__main__":
    main()
