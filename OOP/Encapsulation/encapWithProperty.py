class Person:
    def __init__(self):
        self.__name=""
    def getter(self):
        return self.__name
    def setter(self,val):
        self.__name=val
    getset=property(getter,setter)
p1=Person()
p1.getset='Peter'
res=p1.getset
print(res)