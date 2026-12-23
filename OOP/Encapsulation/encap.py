class Person:
    def __init__(self):
        self.__name= ""
    def setter(self,n):
        self.__name=n
    def getter(self):
        return self.__name
p1=Person()
print(p1.getter())

p1.setter("peter")
print(p1.getter())
