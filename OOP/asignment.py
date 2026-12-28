# Examples of the five common inheritance types in Python.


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


# 5. Hybrid inheritance:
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


