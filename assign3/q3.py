import datetime

print("Calculator Logger. Type 'exit' to quit.")

while True:
    try:
        nums = list(map(int, input("Enter list of integers (space separated): ").split()))
        if not nums:
            continue

        a = nums[0]
        for num in nums[1:]:
            print(f"\nOperations with {a} and {num}:")
            print(f"Addition: {a + num}")
            print(f"Subtraction: {a - num}")
            print(f"Multiplication: {a * num}")
            if num != 0:
                print(f"Division: {a / num:.2f}")
            else:
                print("Division: Cannot divide by zero")

        choice = input("\nContinue? (y/n): ").lower()
        if choice == 'n':
            break
    except:
        print("Invalid input! Please enter numbers only.")

# Display log file content
print("\n=== Log File Content ===")
try:
    with open("calculations.log", "r") as f:
        print(f.read())
except FileNotFoundError:
    print("No log file yet.")