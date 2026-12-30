class Car:
    def __init__(self):
        self.__brand=""
    def getter(self):
        return self.__brand
    def setter(self,val):
        self.__brand=val
    getset=property(getter,setter)
c1=Car()

c1.getset='BMW'
res=c1.getset
print(res)