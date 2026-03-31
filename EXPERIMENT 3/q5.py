a=int(input("enter the mark of Hindi out of 50: "))
b=int(input("enter the mark of Math out of 50: "))
c=int(input("enter the mark of English out of 50: "))
d=int(input("enter the mark of OOP out of 50: "))
e=int(input("enter the mark of AJava out of 50: "))

p=(a+b+c+d+e)/250*100

if(a>50 and b>50 and c>50 and d>50 and e>50):
    print("Enter the correct marks out of total 50.")
elif(p>=90 and p<=100):
    print("The grade is O")
elif(p>=80 and p<=90):
    print("The grade is E")
elif(p>=70 and p<=80):
    print("The grade is A")
elif(p>=60 and p<=70):
    print("The grade is B")
elif(p>=50 and p<=60):
    print("The grade is C")
elif(p>=40 and p<=50):
    print("The grade is D")
else:
    print("Fail")

