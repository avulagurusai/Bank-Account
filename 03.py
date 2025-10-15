class BankAccount:

    def __init__(self,owner, balance):
        self.owner = owner        # public
        self.__balance = balance  # private

    def bygetter(self):
        return self.__balance

    def bysetter(self,amount):
        if amount >= 0:
            self.__balance = amount

        else:
            print("Invalid amount!")


obj =BankAccount("teja",5300)

print(obj.bygetter())

obj.bysetter(54000)
print(obj.bygetter())

#Direct access
#print(obj.__balance)
