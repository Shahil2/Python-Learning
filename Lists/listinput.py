# num=list(map(int,input("Enter 5 input values:").split()))
# print(num)

list=[]
i=0
# for i in range(5):
#     n=int(input("Enter number: "))
#     list.append(n)
#     list.insert(i,n)
# print(list)
# for i in list:
#     print(i)
while i!=5:
    num=int(input("Enter number:"))
    # list.append(num)
    list.insert(i, num)
    i+=1
print(list)
i=0
while i!=5:
    print(list[i])
    i+=1
