def fun1():
    print("Inside Fun1")
def fun2(ptr):
    print("Entering Fun2")
    ptr()
    print("Leaving Fun2")

fun1()
fun2(fun1)