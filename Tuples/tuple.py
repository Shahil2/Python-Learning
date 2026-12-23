# t1=(10,20,30)
# print(t1)
# print(type(t1))
# t2=(10,"Python",12.3)
# print(t2)
# print(type(t2))
# t3=(10)
# print(t3)
# print(type(t3))
# t4=(3,)
# print(t4)
# print(type(t4))

# l=[10,20,30]
# print(l)
# l[1]=200
# print(l)
# t=(10,20,30)
# print(t)
# t[1]=200
# print(t)


 # tuple insetion and deletion
# t=(10,20,30,40,50)
# print(t)
# t1=t[:2]+(25,)+t[2:]
# print(t1)
# t2=t1[:2]+t1[3:]
# print(t2)

# Packing and Unpacking
# studentInfo=("Peter",[10,20,30])
# print(type(studentInfo))
# name,mark=studentInfo
# print(name)
# print(type(name))
# print(mark)
# print(type(mark))


# name=['Virat','Rohit','Dhoni','ABC']
# jersy_no=[18,45,7,17]
# county=['London','IND','IND']
# ipt_team=["RCB","MI"]
# res=list(zip(name,jersy_no,county,ipt_team))
# print(res)
#
# from itertools import zip_longest
# name=['Virat','Rohit','Dhoni','ABC']
# jersy_no=[18,45,7,17]
# county=['London','IND','IND']
# ipt_team=["RCB","MI"]
# res=list(zip_longest(name,jersy_no,county,ipt_team))
# print(res)

from itertools import zip_longest
name=['Virat','Rohit','Dhoni','ABC']
jersy_no=[18,45,7,17]
county=['London','IND','IND']
ipt_team=["RCB","MI"]
res=list(zip_longest(name,jersy_no,county,ipt_team,fillvalue="#"))
print(res)