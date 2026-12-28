import time
class Demo:
    def printName(self):
        l=['Peter','Chandru','Vinay']
        for i in l:
            print(i)
            time.sleep(3)
    def printNumber(self):
        for i in range(10):
            print(i)
            time.sleep(2)
    def add(self):
        a=10
        b=20
        c=a+b
        print(c)
d1=Demo()
d1.printName()
d1.printNumber()
d1.add()