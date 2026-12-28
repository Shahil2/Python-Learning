"""Examples of the five common inheritance types in Python.
"""


# 1. Single inheritance: one child class inherits from one parent class.
class Animal:
    def eat(self):
        print("Animal eats")


class Dog(Animal):
    def bark(self):
        print("Dog barks")


# 2. Multiple inheritance: one child class inherits from multiple parents.
class Printer:
    def print_page(self):
        print("Printing a page")


class Scanner:
    def scan_page(self):
        print("Scanning a page")


class AllInOne(Printer, Scanner):
    pass


# 3. Multilevel inheritance: a class inherits from a child class in a chain.
class Vehicle:
    def move(self):
        print("Vehicle moves")


class Car(Vehicle):
    def carry_passengers(self):
        print("Car carries passengers")


class ElectricCar(Car):
    def charge(self):
        print("Electric car charges")


# 4. Hierarchical inheritance: several child classes inherit from one parent.
class Shape:
    def describe(self):
        print("This is a shape")


class Circle(Shape):
    def draw_circle(self):
        print("Drawing a circle")


class Square(Shape):
    def draw_square(self):
        print("Drawing a square")


# 5. Hybrid inheritance: a combination of inheritance patterns.
# This diamond uses multiple and hierarchical inheritance. Python's MRO
# ensures the shared base is initialized once when super() is used.
class Person:
    def __init__(self, name):
        self.name = name

    def introduce(self):
        print(f"Name: {self.name}")


class Student(Person):
    def __init__(self, name):
        super().__init__(name)

    def study(self):
        print("Studying")


class Employee(Person):
    def __init__(self, name):
        super().__init__(name)

    def work(self):
        print("Working")


class TeachingAssistant(Student, Employee):
    def __init__(self, name):
        super().__init__(name)


if __name__ == "__main__":
    print("1. Single inheritance")
    dog = Dog()
    dog.eat()
    dog.bark()

    print("\n2. Multiple inheritance")
    device = AllInOne()
    device.print_page()
    device.scan_page()

    print("\n3. Multilevel inheritance")
    electric_car = ElectricCar()
    electric_car.move()
    electric_car.carry_passengers()
    electric_car.charge()

    print("\n4. Hierarchical inheritance")
    circle = Circle()
    square = Square()
    circle.describe()
    circle.draw_circle()
    square.describe()
    square.draw_square()

    print("\n5. Hybrid inheritance")
    assistant = TeachingAssistant("Alex")
    assistant.introduce()
    assistant.study()
    assistant.work()
    print("Method resolution order:", [cls.__name__ for cls in TeachingAssistant.mro()])
