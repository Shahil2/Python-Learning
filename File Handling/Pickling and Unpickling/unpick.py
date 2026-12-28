import pickle
class Emp:
    def __init__(self,n,a):
        self.name=n
        self.age=a
    def display(self):
        print(self.name)
        print(self.age)

f=open('out.txt','rb')
e=pickle.load(f)
print("Oject is retrived")
e.display()
f.close()