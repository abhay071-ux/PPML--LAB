members=[]
n=int (input("enter no of members"))
i=0
while i<n:
    name = input("member name=")
    members.append(name)
    i+=1
    members=list(set(members))
    members.sort()
    print ("members list after removing duplicate & sorting")
    print(members)