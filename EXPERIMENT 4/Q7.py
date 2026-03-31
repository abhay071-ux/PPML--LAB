n1 = int(input("Enter first number: "))
n2 = int(input("Enter second number: "))

# Reverse first number
rev1 = 0
temp = n1
while temp > 0:
    digit = temp % 10
    rev1 = rev1 * 10 + digit
    temp //= 10

# Reverse second number
rev2 = 0
temp = n2
while temp > 0:
    digit = temp % 10
    rev2 = rev2 * 10 + digit
    temp //= 10

print("Reversed first number:", rev1)
print("Reversed second number:", rev2)
