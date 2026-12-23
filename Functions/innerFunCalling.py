def outer():
    print("outer fun")
    a=10
    def inner():
        print("Inner Function")
    return inner
f=outer()
f()
