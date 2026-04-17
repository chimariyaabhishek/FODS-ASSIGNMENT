def addition(a, b):
    return a + b
def multiplication(a, b):
    return a * b
def division(a, b):
    if b == 0:
        return "Error: Division by zero is not allowed!"
    return a / b
def floor_division(a, b):
    if b == 0:
        return "Error: Division by zero is not allowed!"
    return a // b
def exponentiation(a, b):
    return a ** b
def display_result(operation, a, b, symbol, result):
    print(f"  {operation:<20}: {a} {symbol} {b} = {result}")
def main():
    print("=" * 50)
    print("       MATHEMATICAL OPERATIONS CALCULATOR")
    print("=" * 50)
    try:
        a = float(input("\nEnter the first number  : "))
        b = float(input("Enter the second number : "))
    except ValueError:
        print("\n[Error] Please enter valid numbers!")
        return
    a = int(a) if a.is_integer() else a
    b = int(b) if b.is_integer() else b
    print("\n" + "-" * 50)
    print("  RESULTS")
    print("-" * 50)
    display_result("Addition",       a, b, "+",  addition(a, b))
    display_result("Multiplication", a, b, "*",  multiplication(a, b))
    display_result("Division",       a, b, "/",  division(a, b))
    display_result("Floor Division", a, b, "//", floor_division(a, b))
    display_result("Exponentiation", a, b, "**", exponentiation(a, b))
    print("-" * 50)
if __name__ == "__main__":
    main()