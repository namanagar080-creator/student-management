# Student Management System

A beginner-friendly Python **Student Management System** built with:

- OOP using a `Student` class
- JSON file storage
- Modular folder structure
- Menu-driven command-line interface

## Folder Structure

```text
student_management_system/
├── data/
│   └── students.json
├── src/
│   ├── main.py
│   ├── student.py
│   ├── storage.py
│   └── utils.py
├── README.md
└── .gitignore
```

## Features

- Add student
- View all students
- Update student
- Delete student
- Search student by roll number

## Student Details Stored

Each student stores:

- Roll number
- Name
- Age
- Grade
- Course

## How to Run

1. Open a terminal in the project folder.
2. Run the program:

```bash
python src/main.py
```

## How It Works

- `student.py` contains the `Student` class.
- `storage.py` handles reading and writing JSON data.
- `utils.py` contains helper functions for user input and display.
- `main.py` contains the menu-driven program.

## JSON Storage

Student records are saved in:

```text
data/students.json
```

The file uses a JSON list, for example:

```json
[
    {
        "roll_number": "101",
        "name": "Aman",
        "age": 18,
        "grade": "12",
        "course": "Science"
    }
]
```

## Beginner Notes

- The code is split into small functions so it is easier to understand.
- Comments are added throughout the code to explain what each part does.
- The program creates and updates data using JSON, so no database is needed.
