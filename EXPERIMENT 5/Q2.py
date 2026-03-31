lst = [10,20,30,40,50]

i=0
while i< len(lst):
    print(lst[i])
    i+=1

tup = ('apple','banana','cherry')

i=0
while i< len(tup):
        print(tup[i])
        i+=1

d ={1:'one',2:'two',3:'three'}
keys = list (d.keys())
i=0

while i<len(keys):
      key= keys[i]
      print(key,":",d[key])
      i+= 1

s ={5,10,15,20}
s_list = list(s)
i=0

while i<len(s_list):
      print (s_list[i])
      i+=1