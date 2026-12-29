class os:
    def __init__(self):
        self.stats=True
        print("OS is Ready")
        print("OS is installing")
    def getOS(self):
        print("Get good OS")
class Mobile:
    def __init__(self,name):
        self.mname=name
        self.o=os()
        print("Mobile is Ready")
        print("with os is intalled")
m1=Mobile('Nokia')
print(m1.mname)
m1.o.getOS()

del m1
print(m1.o.stats)