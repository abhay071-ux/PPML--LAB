class mom():
    def mskill(self):
        ms = 'art'
        return ms
    
class dad():
    def dskill(self):
        ds = 'Kung-fu'
        return ds
    
class child(mom,dad):
    def cskill(self):
        momsk = self.mskill()
        dadsk = self.dskill()
        print(f'Child have {momsk} and {dadsk} Skills from parents')

obj = child()
obj.cskill()