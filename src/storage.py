"""
This file handles all JSON storage work.

Its job is to:
- read student data from the JSON file
- write student data to the JSON file
- provide helper functions for add, search, update, and delete
"""

import json
from pathlib import Path

from student import Student


# Build the path to the JSON file.
# __file__ gives the current file path.
# parent moves to the src folder.
# parent.parent moves to the project root folder.
DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "students.json"


def load_students():
    """
    Load all students from the JSON file.

    Returns:
        list[Student]: a list of Student objects
    """
    # If the file does not exist, return an empty list.
    if not DATA_FILE.exists():
        return []

    # Open the file in read mode.
    with DATA_FILE.open("r", encoding="utf-8") as file:
        try:
            data = json.load(file)
        except json.JSONDecodeError:
            # If the JSON file is empty or broken, treat it like no data.
            return []

    # Convert each dictionary into a Student object.
    return [Student.from_dict(item) for item in data]


def save_students(students):
    """
    Save all students to the JSON file.

    Args:
        students (list[Student]): list of Student objects to save
    """
    # Make sure the data folder exists before saving.
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)

    # Convert each Student object into a dictionary for JSON storage.
    data = [student.to_dict() for student in students]

    # Write the data into the JSON file with indentation for readability.
    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


def get_all_students():
    """
    Return all students from storage.
    """
    return load_students()


def find_student_by_roll_number(roll_number):
    """
    Search for a student using the roll number.

    Args:
        roll_number (str): roll number entered by the user

    Returns:
        Student or None: matching student if found, otherwise None
    """
    students = load_students()

    # Check every student one by one.
    for student in students:
        if student.roll_number == roll_number:
            return student

    return None


def add_student(student):
    """
    Add a new student to the JSON file.

    Args:
        student (Student): the new student object

    Returns:
        bool: True if added successfully, False if roll number already exists
    """
    students = load_students()

    # Do not allow duplicate roll numbers.
    for existing_student in students:
        if existing_student.roll_number == student.roll_number:
            return False

    students.append(student)
    save_students(students)
    return True


def update_student(updated_student):
    """
    Update an existing student.

    Args:
        updated_student (Student): the student object with new values

    Returns:
        bool: True if update was successful, False if student was not found
    """
    students = load_students()

    # Replace the old student object with the updated one.
    for index, student in enumerate(students):
        if student.roll_number == updated_student.roll_number:
            students[index] = updated_student
            save_students(students)
            return True

    return False


def delete_student(roll_number):
    """
    Delete a student using the roll number.

    Args:
        roll_number (str): roll number of the student to remove

    Returns:
        bool: True if deleted successfully, False if student was not found
    """
    students = load_students()

    # Create a new list without the matching student.
    updated_students = [
        student for student in students if student.roll_number != roll_number
    ]

    # If both lists are the same size, nothing was deleted.
    if len(updated_students) == len(students):
        return False

    save_students(updated_students)
    return True
