# Student Management System

A beginner-friendly, menu-driven **Student Management System** built with Python. It stores student records locally and supports basic Create, Read, Update and Delete (CRUD) operations.

## Features

- View all saved student records
- Add a student with name, age and grade
- Edit an existing student's details
- Remove a student by name
- Keep records between program runs
- Validate menu choices and basic student input

## Tech stack and concepts

- Python 3
- CSV file handling and `pathlib`
- Functions, loops, conditionals, lists and dictionaries
- CRUD operations and input validation

## Run locally

```bash
git clone https://github.com/somyachoukse15/Student-Management-System.git
cd Student-Management-System
python main.py
```

The application creates `student.txt` in the same folder when records are first saved. This local data file is excluded from Git to avoid accidentally publishing student information.

## Data format

Records are stored as CSV rows with three fields: name, age and grade. The program uses Python's built-in `csv` module.

## Current scope

This is a command-line learning project. It does not include a database, authentication, a graphical interface or automated tests.

## Possible next improvements

- Add unique student IDs
- Search and sort student records
- Add automated tests
- Move storage to SQLite
- Build a graphical interface or web application

[GitHub Profile](https://github.com/somyachoukse15)
