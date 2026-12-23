class Vehicle:
    def start(self):
        print("Vehicle is started")
class Car(Vehicle):
    def drive(self):
        print("Driving")
class Bike(Vehicle):
    def ride(self):
        print("Rides")
c1=Car()
c1.drive()
c1.start()
b1=Bike()
b1.start()
b1.ride()