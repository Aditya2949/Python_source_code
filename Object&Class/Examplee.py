class Account:

    def __init__(self,balnc,acc):
        self.balance =  balnc
        self.account = acc

    def debit(self,amount):
        self.balance -=amount
        print("Amount is debited",amount)
        print("Total balance = ",self.get_balance)
    
    def credit(self,amount):
        self.balance += amount
        print("Balance is debited =",amount)
        print("Total balance credited ",self.get_balance)

    def get_balance(self):
        return self.balance
        
A1 = Account(10000,1-328-1283)
A1.debit(2000)
A1.credit(1000)