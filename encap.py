class bankaccount:
    def __init__(self,account_number,customer_name,balance):
        self.account_number=account_number
        self.customer_name=customer_name
        self.__balance=balance
        self.__transactions=[]

    def deposit(self,amount):

        if amount<=0:
            print("invalid amount deposited")
            return
        self.__balance+=amount
        self.__transactions.append(f"Deposit amount:{amount}")


    def withdraw(self,amount):
        if amount<=0:
            print("invalid amount")

        elif amount>self.__balance:
            print("insufficient balance")

        else:
            self.__balance-=amount
            self.__transactions.append(f"withdraw:{amount}")

            print("withdraw sucess")

    def transfer(self,another_account,amount):
        if amount<=0:
            print("Invalid amount")

        elif amount>self.__balance:
            print("insufficient balance")
        else:
            self.__balance-=amount
            another_account.__balance+=amount

            self.__transactions.append(f"tranfer ammount:{amount} to {another_account.account_number}")

            another_account.__transactions.append(f"Recieved amount:{amount} from {self.account_number}")

            print("transaction success")

    def check_balance(self):
        print("available balance",self.__balance)

    def show_transaction(self):
        print("Transaction history:")

        for trans in self.__transactions:
                    print(trans)

act1=bankaccount("A101","abhinand",30000)
act2=bankaccount("A102","Rahul",20000)

act1.deposit(15000)

act1.withdraw(5000)

act1.transfer(act2,20000)

print("Act1 transactions:")
act1.check_balance()
act1.show_transaction()

print("Act2 transactions:")
act2.check_balance()
act2.show_transaction()