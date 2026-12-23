class A:
    def __init__(self):
        self.a=10
        super().__init__()
class B:
    def __init__(self):
        self.b=100
class C(A,B):
    def __init__(self):
        self.c=1000
        super().__init__()
c1=C()
print(c1.a)
print(c1.b)
print(c1.c)
print(C.mro())

