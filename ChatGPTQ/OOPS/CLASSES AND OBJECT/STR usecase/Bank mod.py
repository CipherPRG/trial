# Challenge: The Printable Bank Account

# --- Problem Statement ---
# Modify the `BankAccount` class to provide a clean, user-friendly string
# representation when an object of the class is printed. Currently, printing
# a BankAccount object shows a cryptic memory address.

# --- Core OOP Concept ---
# This challenge focuses on SPECIAL METHODS (also known as "dunder" methods).
# You will implement the `__str__` method to control how your object is
# converted to a string for functions like print() and str().

# --- Requirements ---
# 1. Take your working `BankAccount` class from the previous exercise.
# 2. Add a `__str__` method to the class.
# 3. This method must RETURN a single formatted string. It should not print anything itself.
# 4. The returned string should look like this: "Account Owner: John Doe, Balance: $1000"

# --- Example Usage ---
# account1 = BankAccount("John Doe", 1000)
# print(account1)  # This should now print the clean, formatted string.
#
# # Expected Output:
# # Account Owner: John Doe, Balance: $1000

# --- Your Code Goes Below ---
class BankAccount:
    def __init__(self , name , balance):
        self.name = name
        self.balance = balance
    def __str__(self):
        return f'Account Owner {self.name} , Balance : {self.balance}'
User001 = BankAccount('John Doe',1000)
print(User001)