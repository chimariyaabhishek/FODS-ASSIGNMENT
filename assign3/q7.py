import csv

class Staff:
    def __init__(self):
        self.emp_id = input("Emp ID: ")
        self.full_name = input("Full Name: ")
        self.address = input("Address: ")
        self.phone = input("Phone: ")
        self.marital = input("Marital Status: ")
        self.dependents = int(input("Dependents: "))
        self.salary = float(input("Salary: "))

    def to_list(self):
        return [self.emp_id, self.full_name, self.address, self.phone,
                self.marital, self.dependents, self.salary]

# Write multiple staff
print("Enter staff details (type 'done' when finished):")
while True:
    name = input("\nFull Name (or 'done'): ")
    if name.lower() == 'done':
        break
    try:
        s = Staff()
        with open("staff.csv", "a", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(s.to_list())
        print("Staff added!")
    except Exception as e:
        print(f"Error: {e}")

# View staff
try:
    with open("staff.csv", "r") as f:
        reader = csv.reader(f)
        print("\n--- Staff List ---")
        for row in reader:
            print(row)
except FileNotFoundError:
    print("No staff records yet.")