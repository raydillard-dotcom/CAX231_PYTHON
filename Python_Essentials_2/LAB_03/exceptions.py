
class InsufficientFundsError(Exception):
    """Raised when a withdrawal exceeds the available account balance."""

def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        if amount > self.balance:
            raise InsufficientFundsError(
                f"Insufficient funds: cannot withdraw ${amount:.2f} from account {self.account_number}."
            )
        self.balance -= amount
        return self.balance

if __name__ == "__main__":
    from savings import SavingsAccount

    savings = SavingsAccount("SA-1001", "Alice", interest_rate=5.0, balance=1000)
    savings.deposit(200)
    savings.withdraw(150)
    savings.apply_interest()
    print("After interest:", savings)

    try:
        savings.withdraw(2000)
    except InsufficientFundsError as err:
        print(err)
    except ValueError as err:
        print(f"Invalid amount: {err}")