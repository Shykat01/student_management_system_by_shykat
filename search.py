# Search functionality
def find_by_name(student_list):
    print("\n" + "="*50)
    print("SEARCH BY NAME")
    print("="*50)
    
    if len(student_list) == 0:
        print("\nNo students to search.")
        return
    
    search_text = input("\nEnter name to search: ").strip().lower()
    
    if len(search_text) == 0:
        print("Search text can't be empty")
        return
    
    # find matches
    matches = []
    for student in student_list:
        if search_text in student.student_name.lower():
            matches.append(student)
    
    # show results
    show_results(matches, f"name containing '{search_text}'")


def find_by_email(student_list):
    print("\n" + "="*50)
    print("SEARCH BY EMAIL")
    print("="*50)
    
    if len(student_list) == 0:
        print("\nNo students to search.")
        return
    
    search_email = input("\nEnter email to search: ").strip().lower()
    
    if len(search_email) == 0:
        print("Email can't be empty")
        return
    
    # find matches
    matches = []
    for student in student_list:
        if student.student_email.lower() == search_email:
            matches.append(student)
    
    # show results
    show_results(matches, f"email '{search_email}'")


def find_by_roll(student_list):
    print("\n" + "="*50)
    print("SEARCH BY ROLL NUMBER")
    print("="*50)
    
    if len(student_list) == 0:
        print("\nNo students to search.")
        return
    
    roll_input = input("\nEnter roll number to search: ").strip()
    
    if len(roll_input) == 0:
        print("Roll number can't be empty")
        return
    
    # convert to int
    try:
        search_roll = int(roll_input)
    except:
        print("Roll number must be a number")
        return
    
    # find matches
    matches = []
    for student in student_list:
        if student.roll_num == search_roll:
            matches.append(student)
    
    # show results
    show_results(matches, f"roll number {search_roll}")



def show_results(matches, criteria):
    print("\n" + "-"*50)
    
    if len(matches) == 0:
        print(f"No students found with {criteria}")
    else:
        print(f"Found {len(matches)} student(s) with {criteria}:")
        print("-"*50)
        
        count = 1
        for student in matches:
            print(f"\n{count}. {student.display_info()}")
            count += 1
    
    print("-"*50)
    print()


def search_menu(student_list):
    while True:
        print("\n" + "="*50)
        print("SEARCH STUDENTS")
        print("="*50)
        print("\n1. Search by Name")
        print("2. Search by Email")
        print("3. Search by Roll Number")
        print("4. Go Back")
        print("-"*50)
        
        choice = input("\nYour choice (1-4): ").strip()
        
        if choice == '1':
            find_by_name(student_list)
        elif choice == '2':
            find_by_email(student_list)
        elif choice == '3':
            find_by_roll(student_list)
        elif choice == '4':
            break
        else:
            print("\nInvalid choice. Try again.")

