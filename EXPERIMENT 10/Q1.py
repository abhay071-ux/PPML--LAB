class parent():
    def pm(self): #self = gene1
        gene = 'Father'
        return gene

class child(parent):
    def cm(self):  #self = obj
        gene1 = self.pm()
        print(f'Child inherited most {gene1} genes')

obj = child()
obj.cm()
