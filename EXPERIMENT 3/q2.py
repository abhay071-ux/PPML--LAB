a=int(input("enter the 1st cofficient value: "))
b=int(input("enter the 2nd cofficient value: "))
c=int(input("enter the 3rd cofficient value: "))

d=(b**2)-(4*a*c)

if(d>0):
    print("Roots Are Real & Distinct")
elif(d<0):
    print("Roots Are Imaginary")
else:
    print("Roots Are Real & Equal")