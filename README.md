# Student Record Management System

## Overview

The Student Record Management System is a command-line application built with Python that allows efficient management of student data. 

It supports full CRUD operations (Create, Read, Update, Delete) and ensures data persistence using JSON-based file storage.

This project demonstrates understanding of:
- Data structures (lists and dictionaries)
- File handling
- JSON serialization & deserialization
- Exception handling
- Modular programming
- Program flow control

---

## Features

- Add new student records
- View all stored students
- Search for a student by unique ID
- Update student details
- Delete student records
- Persistent data storage using JSON
- Automatic data loading on program startup
- Error handling for missing or corrupted data files

---

## system Architecture

### Data Model

Each student record is stored as a dictionary:

```python
{
    "id": "ST001",
    "name": "Aisha",
    "age": "19",
    "course": "Computer Science"
}

### All student are stored in a list 
students = [ {...}, {...} ]

## To run the program
Run:
python main.py

## Author
Fakunle Azeezat 