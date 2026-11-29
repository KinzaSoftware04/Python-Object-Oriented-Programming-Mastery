class PlatformUser:
    def __init__(self , username , email , wallet):
        self.username = username
        self._email = email
        self.__wallet = wallet
    @property
    def balance(self):
        return self.__wallet
    def credit_wallet(self , amount):
        if amount>0:
            self.__wallet+=amount
            print(f"Amount is {self.__wallet}")
        else:
            print("invalid amount")
    def debit_wallet(self , amount):
        if amount > 0 and amount <= self.__wallet:
             self.__wallet-=amount
             print(f"your balance is { self.__wallet}")
        else:
            print("invalid amount")  
    def __str__(self):
        return f"Username is { self.username} | email { self._email}"
class Merchant(PlatformUser):
    def __init__(self, username, email, wallet , store_name , commision_rate):
        super().__init__(username, email, wallet)
        self.store_name = store_name
        self._commision_rate = commision_rate
    def order_amount(self ,amount):
        if amount > 0 :
            commision_fee = (amount*self._commision_rate)/100
            net_amount = amount -  commision_fee
            self.credit_wallet(net_amount)
            print(f"total Order {amount} | plat form fee {self._commision_rate} and amount given to seller is {self.balance} ")
        else:
            print("invaid order amount")
    def __str__(self):
        return f"{super().__str__()} | store_name {self.store_name} commition rate {self._commision_rate}"  
class VerifiedProMerchant(Merchant):
    def __init__(self, username, email, wallet , store_name , commision_rate , pro_badge_id , bonus_cashback_rate):
        super().__init__(username, email, wallet , store_name , commision_rate)      
        self.pro_badge_id = pro_badge_id 
        self.bonus_cashback_rate = bonus_cashback_rate
    def order_amount(self ,amount):
        super().order_amount(amount)  
        if amount > 0:
            pro_seller_bonus = (amount*self.bonus_cashback_rate)/100
            self.credit_wallet(pro_seller_bonus)
            print("bonus successfully added to your wallet")
        else:
            print("invalid bonus")
   
    def __str__(self):
        return f"{super().__str__()} |Store name is {self.store_name} | Badge ID is {self.pro_badge_id} | wallet balance is {self.balance}"
c1 = VerifiedProMerchant("Kinza" , "kinzajaved022@gmail.com" , 500 , "Electric Store" , 10 ,6789 , 20)
c1.order_amount(1000)
c1.order_amount(-1000) 
c1.credit_wallet(500) 
c1.debit_wallet(200)
print(c1)