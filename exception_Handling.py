# a=int(input("Enter a number:"))
# b=int(input("Enter a number:"))
# try:
#     res=a/b
#     print(res)
# except Exception as e:
#     print("Error Occurred")
#
#
# def fun1():
#     print("Entering Fun1")
#     try:
#         fun2()
#     except Exception as e:
#         print("Error Occured in Fun1")
#     print("Exiting Fun1")
# def fun2():
#     print("Entering Fun2")
#     try:
#         res=10/0
#         print(res)
#     except Exception as e:
#         print("Error Occured in Fun2")
#         raise e
#     finally:
#         print("Existing Fun2")
# print("Pgm is started")
# fun1()
# print("Pgm ended")

# try:
#     a=int(input("Enter a value:"))
#     b=input("Enter a value:")
#     res=a/b
#     print(res)
# except ValueError:
#     print("ITs a  Value Error")
# except ZeroDivisionError:
#     print("Its a Zero division Error")
# except Exception as e:
#     print("Other Error")


try:
    a=int(input("Enter a value:"))
    b=int(input("Enter a value:"))1
    res=a/b
    print(res)
except Exception as e:
    print("Error Occurred")
    print(e.__str__())