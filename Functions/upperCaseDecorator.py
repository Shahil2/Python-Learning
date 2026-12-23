def main():
    str = input("Enter a string:")
    return str
def outer(ptr):
    print("Program to String Uppercase")
    def inner():
        str=ptr()
        str1 = str.upper()
        print(str1)
    return inner
ref=outer(main)
ref()