#a = int(input('Enter a: '))
#b = int(input('Enter b: '))
#c = a+b
#print(c)
class number():
    def __init__(self,value):
        self.value = value

    def __add__(self,other):
        return number(self.value+other.value)

    def display(self):
        print(self.value)

    def __add__(self):
        return number(self.value+self.other)

n1 = number(10)
n2 = number(20)
display(n1,n2)