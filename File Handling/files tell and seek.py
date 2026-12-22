f1=open('names.txt', 'r')
pos1=f1.tell()
print(pos1)

print(f1.read(6))
pos2=f1.tell()
print(pos2)

f1.seek(0)

pos3=f1.tell()
print(pos3)

res2=f1.read(8)
print(res2)
pos4=f1.tell()
print(pos4)
f1.close()