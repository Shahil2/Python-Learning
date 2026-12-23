class Book:
    def __init__(self,page):
        self.__pages=page
    def setter(self,value):
        if value>0:
            self.__pages=value
    def getter(self):
        return self.__pages

b1=Book(100)
r1=b1.getter()
print(r1)
b1.setter(200)
r2=b1.getter()
print(r2)
b1.setter(-99)
r3=b1.getter()
print(r3)