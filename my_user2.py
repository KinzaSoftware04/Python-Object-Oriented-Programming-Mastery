class Wallet:
    def __init__(self , owner_name ,balance):
        self.owner_name = owner_name
        self.__balance  = balance
    @property
    def balance(self):
        return self.__balance
    def add_money(self ,amount):
        if amount <=0:
            print("transaction failed")
        else:
            self.__balance+=amount
            print(f"balance is: {self.__balance}")
    def cut_money(self , amount):
        self.__balance -= amount
class CashbackWallet(Wallet):
    def __init__(self , owner_name ,balance , cashback_rate):
     super().__init__( owner_name ,balance)
     self.cashback_rate = cashback_rate
    def spend_with_cashback(self , amount):
        if amount <=0:
            print("invalid amount")
        elif amount > self.balance:
            print("Insufficient balance")
        else:
            self.cut_money(amount)
            cash_back =  amount*self.cashback_rate/100
            self.add_money(cash_back)
            print(f"@{self.owner_name} has {self.balance}")
    def __str__(self):
        return f"@{self.owner_name} has {self.balance} balance with {self.cashback_rate}"
c1 = CashbackWallet("Kinza" , 2000 ,20)
c1.add_money(400)
c1.spend_with_cashback(500)
c1.spend_with_cashback(-500)
print(c1)


            


 

     

    


