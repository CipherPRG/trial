# Challenge 1: The Bank Account

# --- Problem Statement ---
# Create a `BankAccount` class that encapsulates the data and behavior of a bank account.
# The class should securely manage the account's balance by providing safe methods
# for deposits and withdrawals, preventing the account from being overdrawn.

# --- Core OOP Concept ---
# This challenge focuses on ENCAPSULATION. Your goal is to bundle the account's data
# (owner, balance) and its operations (deposit, withdraw) into a single object.
# The methods will act as a protective barrier, ensuring the data remains in a valid state.

# --- Requirements ---
# 1. The `__init__` method should accept `owner_name` and an initial `balance`.
# 2. Implement a `deposit(amount)` method that adds money to the account.
# 3. Implement a `withdraw(amount)` method that subtracts money from the account.
#    - This method must include a check to prevent the balance from going below zero.
#    - If a withdrawal amount is greater than the current balance, print an
#      "Insufficient funds" message and do not modify the balance.
# 4. Implement a `display_balance()` method that prints the owner's name and current balance.

# --- Example Usage ---
# account1 = BankAccount("John Doe", 1000)
# account1.display_balance()  # Expected: John Doe's Balance: 1000
# account1.deposit(500)
# account1.display_balance()  # Expected: John Doe's Balance: 1500
# account1.withdraw(2000)     # Expected: Insufficient funds
# account1.withdraw(1200)
# account1.display_balance()  # Expected: John Doe's Balance: 300

# --- Your Code Goes Below ---
class BankAccount:
    def __init__(self , name , balance):
        self.name = name
        self.balance = balance
    def deposit(self, amount):
        # The method receives the amount directly.
        if amount > 0:
            self.balance += amount
            print(f"Deposited: {amount}. New Balance: {self.balance}")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        # The method receives the amount and checks it against the balance.
        if 0 < amount <= self.balance:
            self.balance -= amount
            print(f"Withdrew: {amount}. New Balance: {self.balance}")
        else:
            print("Insufficient funds or invalid amount.")
    def display(self):
        print(f'Your current balance is {self.balance} for the user {self.name}')
User001 = BankAccount('John Doe',1000)
User001.display()
User001.deposit(500)
User001.display()
User001.withdraw(2000)
User001.withdraw(1500)
User001.display()