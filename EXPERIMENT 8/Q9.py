def s (p,t,r):
    return (p*t*r)/100
p=int(input("principle amount:"))
t=int(input("time:"))
r=float(input("rate of interest"))
si=s(p,t,r)
print("simple_interest=",si)