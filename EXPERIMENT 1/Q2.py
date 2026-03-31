import math
a=float(input("Enter the 1st side:"))
b=float(input("Enter the 2nd side:"))
c=float(input("Enter the 3rd side:"))
s=(a+b+c)/2
area=math.sqrt(s*(s-a)*(s-b)*(s-c))
print("Area of triangle:",area)
