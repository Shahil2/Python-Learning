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

# class person:
#     def __init__(self):
#         self.name='a'
#     def display(self):
#         print('Inside display1')
#     def display(self):
#         print('Inside display2')
# p1=person()
# print(p1.name)
# p1.display()
# p1.display()