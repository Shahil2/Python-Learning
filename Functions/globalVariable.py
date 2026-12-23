# a= 10
# def func1():
#     a=100
#     b=200
#     print(a)
#     print(b)
# def func2():
#     b=300
#     print(a)
#     print(b)
# func1()
# func2()

a= 10  #Global Varibale
def func1():
    global a
    a=100  # Local Variable
    b=200
    print(a)
    print(b)
def func2():
    global a
    a=150
    b=250
    print(a)
    print(b)
print(a)
func1()
print(a)
func2()
print(a)

