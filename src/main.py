"""
This is the main file of the project.

It shows a menu to the user and calls the correct function
based on the user's choice.
"""

from student import Student
from storage import (
    add_student,
    delete_student,
    find_student_by_roll_number,
    get_all_students,
    update_student,
)
from utils import (
    get_non_empty_input,
    get_optional_positive_int_input,
    get_optional_text_input,
    get_positive_int_input,
    pause,
    print_line,
    print_title,
)


def show_menu():
    """
    Display the main menu options.
    """
    print_title("Student Management System")
    print("1. Add Student")
    print("2. View Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Search Student by Roll Number")
    print("6. Exit")
    print_line()


def add_student_menu():
    """
    Take student details from the user and save a new student.
    """
    print_title("Add Student")

    # Collect all required details one by one.
    roll_number = get_non_empty_input("Enter roll number: ")
    name = get_non_empty_input("Enter name: ")
    age = get_positive_int_input("Enter age: ")
    grade = get_non_empty_input("Enter grade: ")
    course = get_non_empty_input("Enter course: ")

    # Create a Student object using the entered values.
    student = Student(roll_number, name, age, grade, course)

    # Save the student if the roll number is unique.
    if add_student(student):
        print("Student added successfully.")
    else:
        print("A student with this roll number already exists.")

    pause()


def view_students_menu():
    """
    Display all saved students.
    """
    print_title("View Students")

    students = get_all_students()

    if not students:
        print("No students found.")
        pause()
        return

    # Print each student in a numbered list.
    for index, student in enumerate(students, start=1):
        print(f"{index}. {student}")

    pause()


def search_student_menu():
    """
    Search and display a student by roll number.
    """
    print_title("Search Student")

    roll_number = get_non_empty_input("Enter roll number to search: ")
    student = find_student_by_roll_number(roll_number)

    if student:
        print("Student found:")
        print(student)
    else:
        print("Student not found.")

    pause()


def update_student_menu():
    """
    Update the details of an existing student.
    """
    print_title("Update Student")

    roll_number = get_non_empty_input("Enter roll number to update: ")
    existing_student = find_student_by_roll_number(roll_number)

    if not existing_student:
        print("Student not found.")
        pause()
        return

    print("Leave a field blank to keep the old value.")

    # Ask for new values. If blank, keep old values.
    new_name = get_optional_text_input(
        f"Enter new name ({existing_student.name}): ",
        existing_student.name,
    )
    new_age = get_optional_positive_int_input(
        f"Enter new age ({existing_student.age}): ",
        existing_student.age,
    )
    new_grade = get_optional_text_input(
        f"Enter new grade ({existing_student.grade}): ",
        existing_student.grade,
    )
    new_course = get_optional_text_input(
        f"Enter new course ({existing_student.course}): ",
        existing_student.course,
    )

    # Create a new object with updated values.
    updated_student = Student(
        roll_number=existing_student.roll_number,
        name=new_name,
        age=new_age,
        grade=new_grade,
        course=new_course,
    )

    if update_student(updated_student):
        print("Student updated successfully.")
    else:
        print("Update failed.")

    pause()


def delete_student_menu():
    """
    Delete a student using the roll number.
    """
    print_title("Delete Student")

    roll_number = get_non_empty_input("Enter roll number to delete: ")

    if delete_student(roll_number):
        print("Student deleted successfully.")
    else:
        print("Student not found.")

    pause()


def main():
    """
    Start the program and keep it running until the user chooses Exit.
    """
    while True:
        show_menu()
        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            add_student_menu()
        elif choice == "2":
            view_students_menu()
        elif choice == "3":
            update_student_menu()
        elif choice == "4":
            delete_student_menu()
        elif choice == "5":
            search_student_menu()
        elif choice == "6":
            print("Exiting the program. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 6.")
            pause()


# This makes sure main() runs only when this file is executed directly.
if __name__ == "__main__":
    main()
