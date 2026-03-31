m = int(input("Enter m: "))
n = int(input("Enter n: "))

print(f"Prime numbers between {m} and {n} are:")

for num in range(m, n + 1):
    if num > 1:
        is_prime = True
        for i in range(2, int(num ** 0.5) + 1):
            if num % i == 0:
                is_prime = False
                break
        if is_prime:
            print(num, end=" ")

