def is_armstrong(num_str):
    if not num_str.isdigit():
        print("Invalid input! Please enter a numeric string.")
        return
    num = int(num_str)
    power = len(num_str)
    calc_parts = []
    values = []
    total = 0
    for digit in num_str:
        calc_parts.append(f"{digit}^{power}")
        value = int(digit) ** power
        values.append(str(value))
        total += value
    print("=" * 45)
    print("         ARMSTRONG NUMBER CHECKER")
    print("=" * 45)
    print(f"\n  Input         : {num}")
    print(f"  No. of Digits : {power}")
    print(f"  Calculation   : {' + '.join(calc_parts)}")
    print(f"  Values        : {' + '.join(values)}")
    print(f"  Sum           : {total}")
    print(f"  Original      : {num}")
    print("-" * 45)
    if total == num:
        print(f"  ✅ {num} IS an Armstrong Number!")
    else:
        print(f"  ❌ {num} is NOT an Armstrong Number!")
    print("=" * 45)
user_input = input("Enter a number : ")
is_armstrong(user_input)