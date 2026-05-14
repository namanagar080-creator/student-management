"""
This file contains helper functions.

Helper functions keep the main program shorter and easier to understand.
"""


def print_line():
    """
    Print a simple separator line.
    """
    print("-" * 50)


def print_title(title):
    """
    Print a title with separator lines around it.

    Args:
        title (str): the heading to display
    """
    print_line()
    print(title)
    print_line()


def get_non_empty_input(message):
    """
    Ask the user for input until a non-empty value is entered.

    Args:
        message (str): text shown to the user

    Returns:
        str: a non-empty string
    """
    while True:
        value = input(message).strip()

        if value:
            return value

        print("Input cannot be empty. Please try again.")


def get_positive_int_input(message):
    """
    Ask the user for a positive whole number.

    Args:
        message (str): text shown to the user

    Returns:
        int: a validated positive integer
    """
    while True:
        value = input(message).strip()

        # isdigit() checks if the string contains only digits.
        if value.isdigit() and int(value) > 0:
            return int(value)

        print("Please enter a positive number.")


def get_optional_text_input(message, current_value):
    """
    Ask the user for text during update.

    If the user presses Enter without typing anything,
    the old value is kept.
    """
    value = input(message).strip()

    if value:
        return value

    return current_value


def get_optional_positive_int_input(message, current_value):
    """
    Ask the user for an optional positive number during update.

    If the user presses Enter, the old value is kept.
    """
    while True:
        value = input(message).strip()

        if value == "":
            return current_value

        if value.isdigit() and int(value) > 0:
            return int(value)

        print("Please enter a positive number or press Enter to keep the old value.")


def pause():
    """
    Pause the program so the user can read the output.
    """
    input("\nPress Enter to continue...")
