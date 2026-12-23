# student={
#     "name":"Abhi",
#     "age":24,
#     "address":"Palakkad"
# }
# print(student)
# # print(type(student))
# student["usn"]=1202
# print(student)
# student["age"]=20
# print(student)
# emp={
#     "name ":"Udayi",
#     "age":91,
#     "address":"Africa"
# }
# print(emp)
# for i in emp:
#     print(i)
# for i in emp:
#     print(emp[i])
# for i in emp.values():
#     print(i)
# for i in emp.keys():
#     print(i)
# for i in emp.items():
#     print(i)
# Person={
#     "Name":"Rahul",
#     "age":91,
#     "Phonenumber":{"mob":1122,"land":7799},
#     "addr":{"Per":"thailand","resi":"zinbu"}
# }
# print(Person)
# print(Person["Name"])
# print(Person["Phonenumber"]["mob"])
# print(Person["addr"]["resi"])
# import copy
#
# customer={"Name":"Amar",
#           "age":60,
#           "phone":{"mob":7420,
#                    "land":8420
#                    }
#
#           }
# c1=customer
# c2=customer.copy()
# c3=copy.deepcopy(customer)
# customer["age"]=70
# customer["phone"]["land"]=5812
# print(c1)
# print(c2)
# print(c3)

emp_id=[101,102,103,104]
names=["Gaythri","Lakshmi","Rani","Sita"]
res=dict(zip(emp_id,names))
print(res)
sal=[8000,10000,5000,15000]
addr=["BTM","Kormangala","HSR","JP Nagar"]
# res1=dict(zip(emp_id,names,sal,addr)
# print(res1)
info=list(zip(names,sal,addr))
res2=dict(zip(emp_id,info))
print(res2)