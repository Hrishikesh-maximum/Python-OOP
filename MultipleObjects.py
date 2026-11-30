class bank:
    def __init__(self, acc_no, bal):
        self.acc_no = acc_no
        self.bal = bal

    def deposit(self, amount):
        self.bal += amount

    def getBal(self):
        print("Balance =", self.bal)


acc_no = 1234
bal = 1234567
amount = 10000
b1 = bank(acc_no, bal)
b1.deposit(amount)
b1.getBal()
