print("1. Use default range (1000 to 2500)")
print("2. Enter your own range")
choice = int(input("Enter your choice (1 or 2): "))
if choice == 1:
    start = 1000
    end = 2500
elif choice == 2:
    start = int(input("Enter starting number: "))
    end = int(input("Enter ending number: "))
else:
    print("Invalid choice!")
    exit()
print("\nNumbers divisible by 9 but not by 6:\n")
for num in range(start, end + 1):
    if num % 9 == 0 and num % 6 != 0:
        print(num)