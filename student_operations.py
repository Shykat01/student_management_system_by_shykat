# Student management operations
from student import Student
from validation import check_name, check_roll, check_email, check_department, ask_yes_no
from file_operations import save_to_file, get_all_roll_numbers

def add_new_student(student_list):
    print("\n" + "="*50)
    print("ADD NEW STUDENT")
    print("="*50)
    
    # get name
    while True:
        name = input("\nStudent Name: ").strip()
        valid, msg = check_name(name)
        if valid:
            break
        print(f"Error: {msg}")
    
    # get roll number
    existing_rolls = get_all_roll_numbers(student_list)
    while True:
        roll_input = input("Roll Number: ").strip()
        valid, roll, msg = check_roll(roll_input, existing_rolls)
        if valid:
            break
        print(f"Error: {msg}")
    
    # get email
    while True:
        email = input("Email: ").strip()
        valid, msg = check_email(email)
        if valid:
            break
        print(f"Error: {msg}")
    
    # get department
    while True:
        dept = input("Department: ").strip()
        valid, msg = check_department(dept)
        if valid:
            break
        print(f"Error: {msg}")
    
    # create student object
    new_student = Student(name, roll, email, dept)
    student_list.append(new_student)
    
    # save to file
    if save_to_file(student_list):
        print("\n" + "="*50)
        print("Student added successfully!")
        print(new_student.display_info())
        print("="*50)
        return True
    else:
        # remove if save failed
        student_list.pop()
        print("Failed to save student")
        return False


def show_all_students(student_list):
    print("\n" + "="*70)
    print("ALL STUDENT RECORDS")
    print("="*70)
    
    if len(student_list) == 0:
        print("\nNo students in database yet.")
        print("Add some students first!\n")
        return
    
    print(f"\nTotal: {len(student_list)} student(s)\n")
    print("-"*70)
    
    # header
    print(f"{'#':<5} {'Name':<20} {'Roll':<10} {'Email':<20} {'Dept':<15}")
    print("-"*70)
    
    # show each student
    count = 1
    for student in student_list:
        print(f"{count:<5} {student.student_name:<20} {student.roll_num:<10} {student.student_email:<20} {student.dept:<15}")
        count += 1
    
    print("-"*70)
    print()


def delete_student(student_list):
    print("\n" + "="*50)
    print("DELETE STUDENT")
    print("="*50)
    
    if len(student_list) == 0:
        print("\nNo students to delete.")
        return False
    
    # get roll number
    while True:
        roll_input = input("\nEnter roll number to delete: ").strip()
        try:
            roll = int(roll_input)
            break
        except:
            print("Please enter a valid number")
    
    # find student
    found_student = None
    found_index = -1
    
    for i in range(len(student_list)):
        if student_list[i].roll_num == roll:
            found_student = student_list[i]
            found_index = i
            break
    
    if found_student is None:
        print(f"\nNo student found with roll number {roll}")
        return False
    
    # show student info
    print("\nStudent found:")
    print("-"*50)
    print(found_student.display_info())
    print("-"*50)
    
    # confirm deletion
    if ask_yes_no("\nAre you sure you want to delete?"):
        student_list.pop(found_index)
        
        if save_to_file(student_list):
            print("\nStudent deleted successfully")
            return True
        else:
            # restore if save failed
            student_list.insert(found_index, found_student)
            print("\nFailed to save changes")
            return False
    else:
        print("\nDeletion cancelled")
        return False
