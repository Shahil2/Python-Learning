# Single Level Inheritance
class A:
    def disp_A(self):
        print("Inside A")
class B(A):
    def disp_B(self):
        print("Inside B")
ob=B()
ob.disp_A()
ob.disp_B()

class A:
    def __init__(self):
        self.a=20
class B(A):
    pass
ob=B()
print(ob.a)

class A:
    def __init__(self):
        self.a=10
class B(A):
    def __init__(self):
        self.b=20
        A.__init__(self)
        super().__init__()
ob=B()
print(ob.b)
print(ob.a)

class Animal:
    def eat(self):
        print("Animal is eating")
class Dog(Animal):
    def sound(self):
        print("Bow Bow")
d=Dog()
d.sound()
d.eat()


