class gparent():
    def gpm(self):
        print('Inherited grandparent method')
class parent(gparent):
    def pm(self):
        print('Inherited parent method')
class child(parent):
    def cld(self):
        print('Child method')