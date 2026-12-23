class Company:
    def login(self):
        print("logging in")
class Developer(Company):
    def coding(self):
        print("Developing the application")

class Tester(Company):
    def tesing(self):
        print("Testing the application")

d1=Developer()
d1.login()
d1.coding()

t1=Tester()
t1.login()
t1.tesing()