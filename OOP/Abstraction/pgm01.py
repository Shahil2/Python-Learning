from abc import ABC,abstractmethod
class Cal(ABC):
    @abstractmethod
    def add(self,a,b):
        pass
    @abstractmethod
    def sub(self,a,b):
        pass
    @abstractmethod
    def mul(self,a,b):
        pass
    @abstractmethod
    def div(self,a,b):
        pass

class Bs_Cal(Cal):
    def add(self,a,b):
        print(a+b)
    def sub(self,a,b):
        print(a-b)
    def mul(self,a,b):
        print(a*b)
    def div(self,a,b):
        print(a/b)
ob=Bs_Cal()
ob.add(10,20)
ob.sub(20,10)
ob.mul(10,3)
ob.div(8,4)