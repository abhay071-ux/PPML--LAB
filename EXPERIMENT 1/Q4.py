import math
a = int(input("Enter the a value: "))
b = int(input("Enter the b value: "))
c = int(input("Enter the c value: "))
d = (b**2) - (4*a*c)
if d < 0:
    print("No real roots")
else:
    r = math.sqrt(d)
    q1 = (-b + r) / (2 * a)
    q2 = (-b - r) / (2 * a)

    print("Root 1:", q1)
    print("Root 2:", q2)




