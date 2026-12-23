class Grandfather:
    def land(self):
        print("10 acres og land")
class Father(Grandfather):
    def house(self):
        print("3BHK")
class Child(Father):
    def gold(self):
        print("100g Gold")
c=Child()
c.land()
c.gold()
c.house()

# Self chaining
# class a:
#     def __init__(self):
#         self.a=10
# class b(a):
#     def __init__(self):
#         self.b=20
#         a.__init__(self)
# class c(b):
#     def __init__(self):
#         self.c=30
#         # a.__init__(self)
#         b.__init__(self)
# ob=c()
# print(ob.c)
# print(ob.b)
# print(ob.a)

print("Multi Level ")
class Add:
    def add(self,a,b):
        print(a+b)
class Sub(Add):
    def sub(self,a,b):
        print(a-b)
class Mul(Sub):
    def mul(self,a,b):
        print(a*b)
class Arth(Mul):
    def div(self,a,b):
        print(a/b)
a1=Arth()
a1.add(10,20)
print("Overwritting")
class A:
    def __init__(self):
        self.a=10
        self.b=50
class B:
    def __init__(self):
        self.a=20
class C:
    def __init__(self):
        self.c=30
        A.__init__(self)
        B.__init__(self)
        A.__init__(self)
    def out(self):
        print(self.a+self.c+self.b)

ot=C()
ot.out()