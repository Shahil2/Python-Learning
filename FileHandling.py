# name=input("Enter a name:")
# f1=open("file.txt","w")
# f1.write(name+"\n")
# f1.close()

name=input("Enter a name:")
f1=open("file.txt","a")
f1.write(name+"\n")
f1.close()


f2=open("file.txt","r")
print(f2.read())