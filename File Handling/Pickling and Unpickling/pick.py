import pickle
class Emp:
    def __init__(self,n,a):
        self.name=n
        self.age=a
    def display(self):
        print(self.name)
        print(self.age)
e1=Emp('Peter',22)
f1=open('out.txt','wb')
pickle.dump(e1,f1)
f1.close()