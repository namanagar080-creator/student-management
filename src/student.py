"""
This file contains the Student class.

The Student class is used to create student objects.
Each object stores the details of one student.
"""


class Student:
    """
    This class represents one student.

    A class is like a blueprint.
    An object created from this class will hold data for one student.
    """

    def __init__(self, roll_number, name, age, grade, course):
        """
        This constructor runs when a new Student object is created.

        It stores all student details inside the object.
        """
        self.roll_number = roll_number
        self.name = name
        self.age = age
        self.grade = grade
        self.course = course

    def to_dict(self):
        """
        Convert the Student object into a dictionary.

        JSON can store dictionaries, so we convert the object before saving.
        """
        return {
            "roll_number": self.roll_number,
            "name": self.name,
            "age": self.age,
            "grade": self.grade,
            "course": self.course,
        }

    @classmethod
    def from_dict(cls, data):
        """
        Create a Student object from a dictionary.

        This is useful when we read student data from the JSON file.
        """
        return cls(
            roll_number=data["roll_number"],
            name=data["name"],
            age=data["age"],
            grade=data["grade"],
            course=data["course"],
        )

    def __str__(self):
        """
        Return a readable string version of the student.

        The __str__ method is automatically used when we print the object.
        """
        return (
            f"Roll Number: {self.roll_number}, "
            f"Name: {self.name}, "
            f"Age: {self.age}, "
            f"Grade: {self.grade}, "
            f"Course: {self.course}"
        )
