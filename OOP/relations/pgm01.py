class Radio:
    def turnOn(self,x):
        if x ==1:
            print("Radio is On")
        else:
            print("Radio is Off")
class Car:
    def __init__(self,min,max):
        self.cmin=min
        self.cmax=max
        self.r=Radio()
c1=Car(60,120)
print(c1.cmax)
print(c1.cmin)
c1.r.turnOn(1)
c1.r.turnOn(0)