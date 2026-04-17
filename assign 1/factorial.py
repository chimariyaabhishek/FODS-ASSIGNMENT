while True:
    try:
        n = int(input("Enter a positive integer: "))
        if n <= 0:
            raise ValueError
        break
    except ValueError:
        print("Invalid input! Please enter a positive integer.")
result = 1
for i in range(2, n + 1):
    result *= i
print(f"Factorial of {n} = {result}")