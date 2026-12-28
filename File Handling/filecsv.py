import csv

with open('emp.csv','w',newline="") as f1:
    var=csv.writer(f1)
    var.writerow(["eid","ename","sal"])
    var.writerows([[101,"Peter",10000],[102,"Priya",8000]])

with open('emp.csv','r') as f2:
    var=csv.reader(f2)
    print(var)
    print(list(var))

with open('emp.csv','a',newline="")as ptr:
    var=csv.writer(ptr)
    var.writerow([103,"Uday",80000])
