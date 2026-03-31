def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

result = gcd(gcd(a, b), c)

print("GCD of", a, b, "and", c, "is", result)


