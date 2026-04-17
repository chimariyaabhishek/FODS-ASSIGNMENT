class Learner:
    def __init__(self):
        self.roll_no = input("Enter Roll No: ")
        self.full_name = input("Enter Full Name: ")
        self.address = input("Enter Address: ")
        self.enrollment_year = input("Enter Enrollment Year: ")
        self.program = input("Enter Program: ")
        self.group = input("Enter Group: ")
    
    def display(self):
        print("\n--- Learner Details ---")
        print(f"Roll No: {self.roll_no}")
        print(f"Full Name: {self.full_name}")
        print(f"Address: {self.address}")
        print(f"Enrollment Year: {self.enrollment_year}")
        print(f"Program: {self.program}")
        print(f"Group: {self.group}")


learner = Learner()
learner.display()