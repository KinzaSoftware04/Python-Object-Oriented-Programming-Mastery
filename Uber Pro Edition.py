class Vehicle:
    def __init__(self , brand , serial_no , locker_code):
        self.brand = brand
        self._serial_no = serial_no
        self.__locker_code = locker_code
    def __str__(self):
        return f"Car brand is: {self.brand}"
    @property
    def view_locked_code(self):
        return self.__locker_code
class Car(Vehicle):
    def __init__(self , brand ,serial_no , locker_code , amount):
        super().__init__(brand , serial_no ,  locker_code)
        self.__account_balance = amount

    def earn_fare(self , amount):
         if amount <=0:
             print("Sorry! Transaction failed")
         else:
             self.__account_balance+=amount
             print(f"account_balance is: {self.__account_balance}")
    def __str__(self):
            return f"Car brand is: {self.brand} | Total account balance is: {self.__account_balance}"
    def display_fleet_card(self):
        print(f" Car brand is: {self.brand} | car Serial no is: {self._serial_no} |locker_code is: {self.view_locked_code}")
        print(f"your account_balance is: {  self.__account_balance}")
my_car= Car("toyota" , 687 ,123 , 1500)

my_car.earn_fare(500)
my_car.earn_fare(-50)
my_car.display_fleet_card()


        




