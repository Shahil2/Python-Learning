class Car:
    def __init__(self):
        self.__brand=""
    def getter(self):
        return self.__brand
    def setter(self,val):
        self.__brand=val
c1=Car()
c1.setter('BMW')
res=c1.getter()
print(res)