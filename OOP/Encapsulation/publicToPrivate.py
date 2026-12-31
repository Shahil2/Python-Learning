class bike:
    def __init__(self):
        self.color='Black'

    def start(self):
        print('Bike is started')
    def disp(self):
        self.start()
b1=bike()
print(b1.color)
b1.disp()