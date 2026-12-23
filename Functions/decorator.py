def main():
    print('inside main')
def outer(ptr):
    print("inside Outer")
    def inner():
        print('Inside Inner')
        ptr()
        print('Leaving Inner')
    print("Leaving Outer")
    return inner
ref=outer(main)
ref()