p=float (input("enter principal amount"))
t=float(input("enter time value"))
r=float(input("enter rate of interest(%):"))

simple_interest=(p*t*r) / 100

amount= p* ((1 +r/100)**t)
compound_interest=amount-p
print ("simple interest",simple_interest)
print ("compound interest",compound_interest)
