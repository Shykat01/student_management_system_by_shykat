# Student Record Management System
# Main program file

from student_operations import add_new_student, show_all_students, delete_student
from search import search_menu
from file_operations import load_from_file

def show_menu():
    print("\n" + "="*50)
    print("STUDENT RECORD MANAGEMENT SYSTEM")
    print("="*50)
    print("\nMenu Options:")
    print("-"*50)
    print("1. Add New Student")
    print("2. View All Students")
    print("3. Delete Student")
    print("4. Search Students")
    print("5. Exit Program")
    print("-"*50)


def main():
    # welcome message
    print("\n" + "="*50)
    print("WELCOME!")
    print("="*50)
    
    # load existing data
    all_students = load_from_file()
    
    # main loop
    while True:
        show_menu()
        
        user_choice = input("\nEnter choice (1-5): ").strip()
        
        if user_choice == '1':
            add_new_student(all_students)
        
        elif user_choice == '2':
            show_all_students(all_students)
        
        elif user_choice == '3':
            delete_student(all_students)
        
        elif user_choice == '4':
            search_menu(all_students)
        
        elif user_choice == '5':
            print("\n" + "="*50)
            print("Thanks for using the system!")
            print("All data saved automatically.")
            print("Goodbye!")
            print("="*50 + "\n")
            break
        
        else:
            print("\n" + "="*50)
            print("Invalid choice!")
            print("Please enter a number between 1 and 5")
            print("="*50)


# run the program
if __name__ == "__main__":
    main()
