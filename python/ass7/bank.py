#Q7.Create a class BankAccountwith:account number balanceAdd methods to deposit and withdraw money

class BankAccount:
    def __init__(self, account_number: int, balance: float):
        self.account_number = account_number
        self.balance = balance

    def deposit(self, amount):
        self.balance = self.balance + amount
        print(f"Deposited amount: {amount}")

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance = self.balance - amount
            print(f"Withdrawn amount: {amount}")
        else:
            print("Insufficient balance")

    def print_details(self):
        print(f"Account number: {self.account_number}")
        print(f"Balance: {self.balance}")


p1 = BankAccount(12345, 5000)

p1.deposit(1000)
p1.withdraw(2000)
p1.print_details()