# Student Management System

A beginner-friendly, menu-driven **Student Management System** built with Python. It stores student records in a local text file and supports basic Create, Read, Update, and Delete (CRUD) operations.

## Features
- View all saved student records
- Add a student with name, age, and grade
- Edit an existing student's details
- Remove a student by name
- Keep records between program runs using `student.txt`
- Validate menu choices and basic student input

## Tech stack and concepts
- Python 3
- File handling with `pathlib`
- CSV reading and writing
- Functions, loops, conditionals, lists, and dictionaries
- CRUD operations and input validation

## Project structure
```text
Student-Management-System/
├── main.py
├── student.txt
└── README.md
```

## Run locally
```bash
git clone https://github.com/somyachoukse15/Student-Management-System.git
cd Student-Management-System
python main.py
```
The application creates `student.txt` in the project folder if it does not exist.

## Data format
Records are stored as CSV rows with three fields: name, age, and grade. The program reads and writes the file using Python's built-in `csv` module.

## Current scope
This is a command-line learning project. It does not currently include a database, authentication, a graphical interface, or automated tests.

## Possible next improvements
- Add unique student IDs
- Search and sort student records
- Add automated tests with `unittest` or `pytest`
- Move storage to SQLite
- Build a graphical interface or web application

## Author
**Somya Choukse** — B.Tech CSE, Data Science

[GitHub Profile](https://github.com/somyachoukse15)
