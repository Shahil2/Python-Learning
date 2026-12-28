import pickle

obj=[10,20,30]
f=open('lsit.txt','wb')
pickle.dump(obj,f)
f.close()

f=open('lsit.txt','rb')
ob=pickle.load(f)
print(ob)
f.close()

