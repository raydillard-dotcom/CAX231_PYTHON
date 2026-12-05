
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
            raise ValueError("Insufficient funds for this withdrawal.")
        self.balance -= amount
        return self.balance

    def __str__(self):
        return (
            f"Account {self.account_number} – Owner: {self.owner}, "
            f"Balance: ${self.balance}"
        )

if __name__ == "__main__":
    account = BankAccount("12345", "Raymond", 500)
    print(account)

    account.deposit(200)
    print("After $200 deposit:", account)

    account.withdraw(150)
    print("After $150 withdrawal:", account)

    try:
        account.withdraw(1000)
    except ValueError as error:
        print(f"Withdrawal failed: {error}")

    account.deposit(200)
    print("After $200 deposit:", account)

    account.withdraw(150)
    print("After $150 withdrawal:", account)

    try:
        account.withdraw(1000)
    except ValueError as error:
        print(f"Withdrawal failed: {error}")