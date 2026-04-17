num = int(input("Enter a number: "))
if num > 0 and num % 2 == 0:
    print("Positive and Even")
elif num > 0 and num % 2 != 0:
    print("Positive and Odd")
elif num < 0 and num % 2 == 0:
    print("Negative and Even")
elif num < 0 and num % 2 != 0:
    print("Negative and Odd")
else:
    print("Zero")