# ------------------------------------------------------------------------------------------ #
# Title: Assignment06_Starter
# Desc: This assignment demonstrates using functions
# with structured error handling
# Change Log: (Who, When, What)
#   RRoot,1/1/2030,Created Script
#   Natalie Turner, 11/16/2025, Completed assignment
# ------------------------------------------------------------------------------------------ #

import json

# Define the Data Constants
MENU: str = '''
---- Course Registration Program ----
  Select from the following menu:  
    1. Register a Student for a Course.
    2. Show current data.  
    3. Save data to a file.
    4. Exit the program.
----------------------------------------- 
'''
FILE_NAME: str = "Enrollments.json"

# Define the Data Variables
students: list = []  # a table of student data
menu_choice: str = ''  # Hold the choice made by the user.

# Processing
class FileProcessor:
    '''Processing JSON files'''

    @staticmethod
    def read_data_from_file(file_name: str, student_data: list):
        '''Read data from JSON file'''
        try:
            file = open(file_name, "r")
            student_data = json.load(file)
            file.close()
        except FileNotFoundError as e:
            IO.output_error_messages("Text file must exist before running this script!", e)
        except Exception as e:
            IO.output_error_messages("There was a non-specific error!", e)
        finally:
            if file.closed == False:
                file.close()
        return student_data

    @staticmethod
    def write_data_to_file(file_name: str, student_data: list):
        '''Write data to file'''
        try:
            file = open(file_name, "w")
            json.dump(student_data, file)
            file.close()
        except TypeError as e:
            IO.output_error_messages("Please check that the data is a valid JSON format", e)
        except Exception as e:
            IO.output_error_messages("There was a non-specific error!", e)
        finally:
            if file.closed == False:
                file.close()

class IO:
    '''Manages user input and output'''

    @staticmethod
    def output_error_messages(message: str, error: Exception = None):
        """ Display error message """
        print(message, end="\n\n")
        if error is not None:
            print("-- Technical Error Message -- ")
            print(error, error.__doc__, type(error), sep='\n')

    @staticmethod
    def output_menu(menu: str):
        """Display menu to the user"""
        print(menu)

    @staticmethod
    def input_menu_choice():
        """Ask user to select from the menu"""
        choice = "0"
        try:
            choice = input("Enter your menu choice number: ")
            if choice not in ("1","2","3","4"):  # Note these are strings
                raise Exception("Please, choose only 1, 2, 3, or 4")
        except Exception as e:
            IO.output_error_messages(e.__str__())  # Not passing the exception object to avoid the technical message
        return choice

    @staticmethod
    def output_student_courses(student_data: list):
        """Display student courses"""
        for student_data in students:
            student_first_name = student_data['first_name']
            student_last_name = student_data['last_name']
            course_name = student_data['course_name']
            print(f'{student_first_name}, {student_last_name}, {course_name}')

    @staticmethod
    def input_student_data(student_data: list):
        try:
            student_first_name = input("Enter your first name: ")
            if not student_first_name.isalpha():
                raise ValueError("First name must contain only letters")
            student_last_name = input("Enter your last name: ")
            if not student_last_name.isalpha():
                raise ValueError("Last name must contain only letters")
            course_name = input("Enter your course name: ")
            student_data = {
                "first_name": student_first_name,
                "last_name": student_last_name,
                "course_name": course_name,
            }
            students.append(student_data)
        except ValueError as e:
            IO.output_error_messages("That value is not the correct type of data!", e)
        except Exception as e:
            IO.output_error_messages("There was a non-specific error!", e)
        return student_data

# Main body
students = FileProcessor.read_data_from_file(file_name=FILE_NAME, student_data=students)

while True:
    IO.output_menu(menu=MENU)
    menu_choice = IO.input_menu_choice()
    if menu_choice == "1":
        IO.input_student_data(student_data=students)
        continue
    elif menu_choice == "2":
        IO.output_student_courses(student_data=students)
        continue
    elif menu_choice == "3":
        FileProcessor.write_data_to_file(file_name=FILE_NAME, student_data=students)
        IO.output_student_courses(student_data=students)
        continue
    elif menu_choice == "4":
        break
