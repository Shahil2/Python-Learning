# name=input("Enter a name:")
# f1=open("file.txt","w")
# f1.write(name+"\n")
# f1.close()

# name=input("Enter a name:")
# f1=open("file.txt","a")
# f1.write(name+"\n")
# f1.close()
#
#
# f2=open("file.txt","r")
# print(f2.read())

f1=open("names.txt", "a")
for i in range(5):
    name=input('Enter a name :')
    f1.write(name+"\n")
f1.close()
f2=open("names.txt", "r")
print(f2.read())
