
class InsufficientFundsError(Exception):
    """Raised when a withdrawal exceeds the available balance."""

class BankAccount:
    def __init__(self, account_number, owner, balance=0):
        self.account_number = account_number
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be greater than zero.")
        self.balance += amount
        return self.balance

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be greater than zero.")
        if amount > self.balance:
            raise InsufficientFundsError(
                f"Insufficient funds: cannot withdraw ${amount:.2f} from account {self.account_number}."
            )
        self.balance -= amount
        return self.balance

    def __str__(self):
        return f"Account {self.account_number} – Owner: {self.owner}, Balance: ${self.balance:.2f}"

if __name__ == "__main__":
    acct = BankAccount("12345", "Ethan", 500)
    print(acct)

    acct.deposit(200)
    print("After deposit:", acct)

    acct.withdraw(150)
    print("After withdrawal:", acct)

    try:
        acct.withdraw(1000)
    except InsufficientFundsError as err:
        print(err)