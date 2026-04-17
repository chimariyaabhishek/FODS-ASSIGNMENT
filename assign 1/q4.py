def natural_log(x, n = 100000000) :
    return round(n * (x ** (1/n) - 1), 4)

def base2_log(x, n = 100000000) :
    return round((natural_log(x, n)/natural_log(2, n)), 4)


num = int(input("Enter a number : "))
if num <= 0 :
    print("Enter positive number greater than 0..")
else :
    print("\n"
    f"cube of {num} : {num ** 3}\n"
    f"cube root of {num} : {round(num ** (1/3), 4)}\n"
    f"Natural logarithm of {num} : {natural_log(num)}\n"
    f"Logarithm of base 2 : {base2_log(num)}\n"
    f"{num} raised to power 6 : {num ** 6}\n")