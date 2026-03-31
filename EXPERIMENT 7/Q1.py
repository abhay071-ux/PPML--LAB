m = int(input("Enter value of m: "))
n = int(input("Enter value of n: "))

numbers = []


for i in range(m, n + 1):
    numbers.append(i)


total = sum(numbers)
avg = total / len(numbers)
largest = max(numbers)
smallest = min(numbers)

print("List:", numbers)
print("Sum =", total)
print("Average =", avg)
print("Largest =", largest)
print("Smallest =", smallest)
