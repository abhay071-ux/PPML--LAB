a=int(input("enter the 1st value: "))
b=int(input("enter the 2nd value: "))
c=int(input("enter the 3rd value: "))

if(a>b and a>c):
    print(f"A is greater : {a}")
elif(b>a and b>c):
    print(f"B is greater : {b}")
else:
    print(f"c is greater : {c}")
