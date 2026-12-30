class Charger:
    def __init__(self,name):
        self.cname=name
    def getCharger(self):
        print("Get good Charger")

class Mobile:
    def __init__(self,name):
        self.mname=name
        self.C=""
    def hasMobile(self,p):
        self.C=p

m1=Mobile('Nokia')
c1=Charger('Ctype')
m1.hasMobile(c1)

print(m1.C.cname)
m1.C.getCharger()

del m1

print(c1.cname)
c1.getCharger()