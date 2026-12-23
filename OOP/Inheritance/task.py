# single level
class Person:
    def display_name(self):
        print("Name: Shahil")

class Student(Person):
    def display_course(self):
        print("Course: B.Tech CSE")

# Object creation
obj = Student()

obj.display_name()
obj.display_course()

# multi level inheritance

class Person:
    def display_name(self):
        print("Name: Shahil")

class Student(Person):
    def display_course(self):
        print("Course: B.Tech CSE")


class Result(Student):
    def display_mark(self):
        print("Mark: 85")

obj = Result()

obj.display_name()
obj.display_course()
obj.display_mark()

# Heirarchical

class Person:
    def display_name(self):
        print("Name: Shahil")

class Student(Person):
    def display_course(self):
        print("Course: B.Tech CSE")

class Teacher(Person):
    def display_subject(self):
        print("Subject: Python")

obj1 = Student()
obj2 = Teacher()

obj1.display_name()
obj1.display_course()

obj2.display_name()
obj2.display_subject()