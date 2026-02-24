#Student Record Management system
import json

students = []


def menu():
    print("\nSTUDENT RECORD MANAGEMENT SYSTEM")
    print("1.Add student")
    print("2.View students")
    print("3.Search student")
    print("4.Update student")
    print("5.Delete student")
    print("6.Exit")
    

def add_student():
    global student
    student_id = input("Enter Student ID: ")
    name = input("Enter student name: ")
    age = input("Enter student age: ")
    course = input("Enter student course: ")

    student = {
        "id": student_id,
        "name": name,
        "age": age,
        "course": course
    }

    students.append(student)

    print("Student added successfully!") 



def view_students():
    if len(students) == 0:
        print("No students found.")
    else:
        print("\List of students:")
        for student in students:
            print("------------------")
            print("ID:", student["id"])
            print("Name:", student["name"])
            print("Age:", student["age"])
            print("Course:", student["course"])


def search_student():
    search_id = input("Enter student ID to search: ")
    found = False

    for student in students:
        if student["id"] == search_id:
            print("\nStudent Found:")
            print("ID:", student["id"])
            print("Name:", student["name"])
            print("Age:", student["age"])
            print("Course:", student["course"])
            found = True
            break

    if not found:
        print("Student not found.")

def update_student():
    update_id = input("Enter student ID to update: ")
    found = False

    for student in students:
        if student["id"] == update_id:
            print("Student found. Enter new details:")

            student["name"] = input("Enter new name: ")
            student["age"] = input("Enter new age: ")
            student["course"] = input("Enter new course: ")

            print("Student updated successfully!")
            found = True
            break
    if not found:
        print("Student not found.")

def delete_student():
    delete_id = input("Enter Student ID to delete: ")
    found = False

    for student in students:
        if student["id"] == delete_id: 
            students.remove(student)
            print("Student deleted successfully!")
            found = True
            break
    
    if not found:
        print("Student not found.")

def save_students():
    with open("students.txt", "w") as file:
        json.dump(students, file)

def load_students():
    global students
    try:
        with open("students.txt", "r") as file:
            students = json.load(file)
    except FileNotFoundError:
        students = []
    except json.JSONDecodeError:
        print("Warning: File is corrupted. Starting with empty records.")
        students = []

load_students()

        

while True:
    menu()
    choice = input("Choose an option (1-6): ")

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
        save_students()
        print ("Data saved.Goodbye")
        break
    else:
        print("Option coming soon...")