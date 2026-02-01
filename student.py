# Student data structure
# This holds info about each student

class Student:
    def __init__(self, student_name, roll_num, student_email, dept):
        self.student_name = student_name
        self.roll_num = roll_num
        self.student_email = student_email
        self.dept = dept
    
    # convert student to dict for saving
    def get_as_dict(self):
        student_dict = {
            'student_name': self.student_name,
            'roll_num': self.roll_num,
            'student_email': self.student_email,
            'dept': self.dept
        }
        return student_dict
    
    # create student from dict when loading
    @staticmethod
    def create_from_dict(student_data):
        return Student(
            student_data['student_name'],
            student_data['roll_num'],
            student_data['student_email'],
            student_data['dept']
        )
    
    def display_info(self):
        info = f"{self.student_name} (Roll: {self.roll_num}) - {self.student_email} [{self.dept}]"
        return info
