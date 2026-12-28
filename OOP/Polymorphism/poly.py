class Payment:
    def pay(self):
        print('Payment through Upi,Debit Card')


class Gpay(Payment):
    def pay(self):
        print('Payment through UPI')
        super().pay()


class Phonepay(Payment):
    def pay(self):
        print('Payment through Debit Card')


g1 = Gpay()
p1 = Phonepay()
g1.pay()
p1.pay()


