import csv

try:
    with open("records.csv", "r", newline="") as file:
        reader = csv.reader(file)
        print(f"{'Student Name':<20} {'Roll No':<10} {'Program':<15} {'Year':<6} {'Group':<10}")
        print("-" * 70)
        for row in reader:
            if row:  # skip empty lines
                print(f"{row[0]:<20} {row[1]:<10} {row[2]:<15} {row[3]:<6} {row[4]:<10}")
except FileNotFoundError:
    print("Error: records.csv file not found!")