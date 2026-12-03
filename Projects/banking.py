class Account:
    
    def __init__(self, bal, acc):
       self.bal = bal
       self.acc = acc
       
    def credit(self, bal):
        self.bal += bal
        print(f"{bal} credited successfully")

    def debit(self, bal):
        self.bal -= bal
        print(f"{bal} debited successfully")

    
    def printBalance(self):
        return self.bal



acc = Account(100, 12345)
acc.credit(10000)
acc.debit(500)
print(f"total balance is {acc.printBalance()}")