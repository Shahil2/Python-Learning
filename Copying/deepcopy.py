import copy

l=[10,20,["Shashank","Sandesh"],30]
print(l)
l1=l.copy()
print(l)
print(l1)
l[2][1]="DevOps"
print(l)
print(l1)
l[0]=100
print(l)
print(l1)
print("Nested DeepCopy")
l2=copy.deepcopy(l)
l[2][1]="sandesh"
print(l)
print(l2)