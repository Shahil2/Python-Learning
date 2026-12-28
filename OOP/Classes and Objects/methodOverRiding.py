class Animal:
    def sound(self):
        print('Animal Sound')

class Cat(Animal):
    def sound(self):
        print('Meow Meows')
        Animal.sound(self)
c1=Cat()
c1.sound()


