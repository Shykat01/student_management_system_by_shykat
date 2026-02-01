# Input validation helpers
import re

def check_name(name_input):
    # name shouldn't be empty
    if not name_input or len(name_input.strip()) == 0:
        return False, "Name can't be empty!"
    
    # at least 2 chars
    if len(name_input.strip()) < 2:
        return False, "Name too short (minimum 2 characters)"
    
    # only letters and spaces allowed
    pattern = r'^[a-zA-Z\s]+$'
    if not re.match(pattern, name_input.strip()):
        return False, "Name should only have letters and spaces"
    
    return True, ""


def check_roll(roll_input, existing_roll_numbers):
    # check empty
    if not roll_input or len(roll_input.strip()) == 0:
        return False, None, "Roll number is required"
    
    # convert to int
    try:
        roll = int(roll_input.strip())
    except:
        return False, None, "Roll number must be a number"
    
    # must be positive
    if roll <= 0:
        return False, None, "Roll number must be positive"
    
    # check if already exists
    if roll in existing_roll_numbers:
        return False, None, f"Roll number {roll} is already taken!"
    
    return True, roll, ""


def check_email(email_input):
    # not empty
    if not email_input or len(email_input.strip()) == 0:
        return False, "Email is required"
    
    # basic email pattern
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    
    if not re.match(pattern, email_input.strip()):
        return False, "Invalid email format (use: name@domain.com)"
    
    return True, ""


def check_department(dept_input):
    # not empty
    if not dept_input or len(dept_input.strip()) == 0:
        return False, "Department can't be empty"
    
    # minimum length
    if len(dept_input.strip()) < 2:
        return False, "Department name too short"
    
    return True, ""


def ask_yes_no(question):
    # keep asking until valid answer
    while True:
        answer = input(f"{question} (yes/no): ").strip().lower()
        if answer == 'yes' or answer == 'y':
            return True
        elif answer == 'no' or answer == 'n':
            return False
        else:
            print("Please type 'yes' or 'no'")
