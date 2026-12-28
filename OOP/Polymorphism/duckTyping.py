class Car:
    def start(self):
        print("Car is started")
    def stop(self):
        print("Car is stopped")
class Bike:
    def start(self):
        print("Bike is started")
    def stop(self):
        print("Bike is Stopped")
c1=Car()
b1=Bike()
def allowVehicle(ref):
    ref.start()
    ref.stop()
allowVehicle(c1)
allowVehicle(b1)