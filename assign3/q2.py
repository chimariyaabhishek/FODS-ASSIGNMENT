import csv

print("Enter student details (type 'exit' to stop):")
while True:
    name = input("Student Name: ")
    if name.lower() == 'exit':
        break
    roll = input("Roll No: ")
    program = input("Program: ")
    year = input("Year: ")
    group = input("Group: ")

    try:
        with open("records.csv", "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([name, roll, program, year, group])
        print("Record added successfully!\n")
    except Exception as e:
        print(f"Error: {e}")