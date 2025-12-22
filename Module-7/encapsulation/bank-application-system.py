"""
Problem Statement:
Design a Bank Account Management System using Encapsulation.

1. Create a 'BankAccount' class with a private balance variable.
2. Allow controlled access to the balance using public methods.
3. Implement deposit and withdrawal operations with validation.
4. Prevent direct access to sensitive account information.
"""

class BankAccount:
    """Represents a bank account with secure balance handling."""

    def __init__(self, initial_balance):
        self.__balance = initial_balance   # Private variable

    def get_balance(self):
        """Returns the current account balance."""
        return self.__balance

    def deposit(self, amount):
        """Deposits a valid amount into the account."""
        if amount > 0:
            self.__balance += amount
            print(f"Deposited ₹{amount}. Current Balance: ₹{self.__balance}")
        else:
            print("Deposit failed: Amount must be greater than zero.")

    def withdraw(self, amount):
        """Withdraws a valid amount if sufficient balance exists."""
        if amount > 0 and amount <= self.__balance:
            self.__balance -= amount
            print(f"Withdrew ₹{amount}. Current Balance: ₹{self.__balance}")
        else:
            print("Withdrawal failed: Invalid amount or insufficient balance.")


# Main execution
if __name__ == "__main__":
    account = BankAccount(1000)

    account.deposit(500)
    account.withdraw(300)
    print(f"Balance accessed via getter: ₹{account.get_balance()}")

    # Attempt to access private variable directly
    try:
        print(account.__balance)
    except AttributeError as error:
        print(f"Direct access error: {error}")
