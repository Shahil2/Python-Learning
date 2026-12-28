name='shahil'
with open('first.txt','w') as f1:
    f1.write(name)

fname=input("Enter a name for file:")
fcontent=input("Enter the content of file:")
with open(fname,'w') as f2:
    f2.write(fcontent)

with open('first.txt','r') as f2:
    res1=f2.read()
    print(res1)

with open(fname,'r') as f2:
    res1=f2.read()
    print(res1)

with open(fname,'r') as f2:
    res1=f2.read(4)
    print(res1)
