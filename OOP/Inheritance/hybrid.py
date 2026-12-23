class Upper:
    @staticmethod
    def up():
        cap=''
        for i in range(ord('A'),ord('Z')):
            cap=cap+chr(i)
        print(cap)

class Alpha(Upper):
    @staticmethod
    def low():
        small=""
        for i in range(ord('a'), ord('z')):
            small = small + chr(i)
        print(small)

class Digit:
    @staticmethod
    def num():
        d=""
        for i in range(0,10):
            d+=str(i)
        print(d)

class character(Alpha,Digit):
    sc='@#*?.!'

c1=character()
c1.up()
c1.low()
c1.num()
print(c1.sc)