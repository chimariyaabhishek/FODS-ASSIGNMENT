start = int(input("Enter start of range: "))
end = int(input("Enter end of range: "))
primes = []
for num in range(start, end + 1):
    if num < 2:
        continue
    is_prime = True
    for i in range(2, num):
        if num % i == 0:
            is_prime = False
            break
    if is_prime:
        primes.append(num)
print("Prime Numbers:", primes)
print("Count:", len(primes))
print("Sum:", sum(primes))