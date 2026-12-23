# s1={10,20,30,40,50,60,70}
# print(s1)
# s2={10,11.9,"Amar"}
# print(s2)
# print(type(s2))
# s3={10,20,30,10,20,30,40}
# print(s3)
# s4={}
# print(type(s4))
# s5={10,20,30,40}
# print(s5[1])
# print(s5[:3])

# enumerate Fuction
# s1={10,20,30,40,}
# for i,j in enumerate(s1):
#     print(i,j)

# empty set
# s=set()
# print(type(s))
# i=0
# while i<=4:
#     num=int(input("Enter a num"))
#     s.add(num)
#     i+=1
# print(s)
# s.update([60,70])
# print(s)
# s.discard(50)
# print(s)

# s1={1,2,3,4}
# s2={3,4,5,6}
# s3=s1.union(s2)
# print(s3)
# s4=s1.intersection(s2)
# print(s4)
# s5=s1.difference(s2)
# print(s5)
# s6=s2.difference(s1)
# print(s6)
# s7=s1.symmetric_difference(s2)
# print(s7)

# subset and superset
s1={1,2,3,4}
s2={1,2}
print(s1.issubset(s2))
print(s1.issuperset(s2))
print(s2.issuperset(s1))
print(s2.issubset(s1))

# Disjoint Set
s1={1,2,3,4,}
s2={3,4,5,6}
s3={5,6,7,8}
print(s1.isdisjoint(s2))
print(s2.isdisjoint(s3))
print(s1.isdisjoint(s3))


# Frozen Set
# s1={1,2,3,4}
# print(s1)
# s1.add(5)

s2=frozenset([1,2,3,4])
# print(s2)
# s2.add(5)
# print(s2)
# s1={1,2,{3,4},5,6}
# print(s1)
s2={1,2,(3,4),5,6}
print(s2)
s3={1,2,{3,4},5,6}
print(s3)