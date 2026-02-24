# Student Record Management System

import json  # Used to store and retrieve data in JSON format

# This list will store all student records in memory
students = []


# Displays the main menu
def menu():
    print("\nSTUDENT RECORD MANAGEMENT SYSTEM")
    print("1. Add student")
    print("2. View students")
    print("3. Search student")
    print("4. Update student")
    print("5. Delete student")
    print("6. Exit")
    

# Adds a new student to the list
def add_student():

    # Collect student details from user
    student_id = input("Enter Student ID: ")
    name = input("Enter student name: ")
    age = input("Enter student age: ")
    course = input("Enter student course: ")

    # Create a dictionary to store student details
    student = {
        "id": student_id,
        "name": name,
        "age": age,
        "course": course
    }

    # Add the student dictionary to the students list
    students.append(student)

    print("Student added successfully!") 


# Displays all students in the system
def view_students():
    # Check if the list is empty
    if len(students) == 0:
        print("No students found.")
    else:
        print("\nList of students:")
        # Loop through each student in the list
        for student in students:
            print("------------------")
            print("ID:", student["id"])
            print("Name:", student["name"])
            print("Age:", student["age"])
            print("Course:", student["course"])


# Searches for a student using their ID
def search_student():
    search_id = input("Enter student ID to search: ")
    found = False  # Flag to check if student exists

    # Loop through students to find matching ID
    for student in students:
        if student["id"] == search_id:
            print("\nStudent Found:")
            print("ID:", student["id"])
            print("Name:", student["name"])
            print("Age:", student["age"])
            print("Course:", student["course"])
            found = True
            break  # Stop loop once found

    if not found:
        print("Student not found.")


# Updates a student's information
def update_student():
    update_id = input("Enter student ID to update: ")
    found = False

    # Search for student by ID
    for student in students:
        if student["id"] == update_id:
            print("Student found. Enter new details:")

            # Replace old details with new input
            student["name"] = input("Enter new name: ")
            student["age"] = input("Enter new age: ")
            student["course"] = input("Enter new course: ")

            print("Student updated successfully!")
            found = True
            break

    if not found:
        print("Student not found.")


# Deletes a student from the list
def delete_student():
    delete_id = input("Enter Student ID to delete: ")
    found = False

    # Search for student and remove them
    for student in students:
        if student["id"] == delete_id: 
            students.remove(student)
            print("Student deleted successfully!")
            found = True
            break
    
    if not found:
        print("Student not found.")


# Saves all students to a file
def save_students():
    # Open file in write mode and store data as JSON
    with open("students.txt", "w") as file:
        json.dump(students, file)


# Loads students from file when program starts
def load_students():
    global students
    try:
        # Open file in read mode and load JSON data
        with open("students.txt", "r") as file:
            students = json.load(file)
    except FileNotFoundError:
        # If file doesn't exist, start with empty list
        students = []
    except json.JSONDecodeError:
        # If file is corrupted
        print("Warning: File is corrupted. Starting with empty records.")
        students = []


# Load existing student data before program starts
load_students()


# Main program loop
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
        save_students()  # Save data before exiting
        print("Data saved. Goodbye!")
        break
    else:
        print("Invalid option. Please choose between 1-6.")