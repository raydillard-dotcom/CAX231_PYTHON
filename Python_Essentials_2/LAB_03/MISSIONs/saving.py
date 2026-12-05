
from bank import BankAccount, InsufficientFundsError


class SavingsAccount(BankAccount):
    def __init__(self, account_number, owner, interest_rate, balance=0):
        super().__init__(account_number, owner, balance)
        self.interest_rate = interest_rate

    def apply_interest(self):
        interest = self.balance * (self.interest_rate / 100)
        self.balance += interest
        return self.balance

    def __str__(self):
        return f"{super().__str__()} | Interest Rate: {self.interest_rate}%"

if __name__ == "__main__":
    savings = SavingsAccount("SA-101", "Ethan", interest_rate=5, balance=500)
    print(savings)

    savings.deposit(250)
    print("After deposit:", savings)

    savings.withdraw(100)
    print("After withdrawal:", savings)

    savings.apply_interest()
    print("After interest:", savings)

    try:
        savings.withdraw(5000)
    except InsufficientFundsError as err:
        print(err)