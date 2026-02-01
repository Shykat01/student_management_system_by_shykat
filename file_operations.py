# File handling for student data
import json
import os
from student import Student

DATA_FILENAME = "students.json"

def save_to_file(student_list):
    # convert all students to dicts
    data_to_save = []
    for s in student_list:
        data_to_save.append(s.get_as_dict())
    
    # write to file
    try:
        file = open(DATA_FILENAME, 'w')
        json.dump(data_to_save, file, indent=4)
        file.close()
        return True
    except Exception as error:
        print(f"Error saving file: {error}")
        return False


def load_from_file():
    # check if file exists first
    if not os.path.exists(DATA_FILENAME):
        print("No previous data found. Starting fresh.")
        return []
    
    # read the file
    try:
        file = open(DATA_FILENAME, 'r')
        data = json.load(file)
        file.close()
        
        # convert dicts back to Student objects
        student_list = []
        for item in data:
            student_list.append(Student.create_from_dict(item))
        
        print(f"Loaded {len(student_list)} student(s) from file.")
        return student_list
    
    except json.JSONDecodeError:
        print("Warning: Data file corrupted. Starting fresh.")
        return []
    except Exception as error:
        print(f"Error loading file: {error}")
        return []


def get_all_roll_numbers(student_list):
    # extract roll numbers from student list
    rolls = []
    for student in student_list:
        rolls.append(student.roll_num)
    return rolls
