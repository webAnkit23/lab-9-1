def prime_generator(limit):
    for num in range(2, limit + 1):
        for i in range(2, int(num ** 0.5) + 1):
            if num % i == 0:
                break
        else:
            yield num

n = int(input("Enter limit: "))
print(f"Prime numbers up to {n}:")
for prime in prime_generator(n):
    print(prime, end=" ")
