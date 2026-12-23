l=[10,20,30,40]

# shallow copy
l1=l
print('before Copy')
print(l)
print(l1)
l1[1]=200
print("After Shallow copy")
print(l)
print(l1)
l2=l.copy()
l2[1]=100
print("after Deep Copy")
print(l)
print(l2)
print("after Nested Deep Copy")

