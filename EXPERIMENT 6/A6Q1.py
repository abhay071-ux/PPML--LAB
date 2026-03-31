n=eval(input("Enter no element in org:"))
org=set()
for i in range(n):
    s=input("Enter Element")
    org.add(s)
copy=set()
for j in org :
    copy.add(j)
print("Original set:",org)
print("Copy set:",copy)
    