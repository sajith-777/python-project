class BankAccount:
    def __init__(self,owner,balance):
        self.__owner=owner
        self.__balance=balance
    def deposit(self,amount):
        if amount>0:
            self.__balance+=amount
            print(f"Deposited: ${amount}")
        else:
            print("invalid deposut amount")
    def withdraw(self,amount):
            if 0<amount<=self.__balance:
                self.__balance-=amount
                print(f"withdraw: ${amount}")
            else:
                print("invalid fund")
    def get_balance(self):
        return self.__balance
    def display(self):
        print("/nAccount Details")
        print("------------------")
        print("Account holder:",self.__name)
        print("current balance:500")
account=BankAccount("deva",500)
account.deposit(500)
account.withdraw(200)
account.display()        