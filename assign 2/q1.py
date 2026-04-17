def calculate_operations(a, b):
    print("First number:", a)
    print("Second number:", b)
    print("Sum:", a + b)
    print("Difference:", a - b)
    print("Product:", a * b)
    if b != 0:
        print("Quotient:", a / b)
    else:
        print("Quotient: Cannot divide by zero")
num1 = int(input("Enter first number : "))
num2 = int(input("Enter second number : "))
calculate_operations(num1, num2)
