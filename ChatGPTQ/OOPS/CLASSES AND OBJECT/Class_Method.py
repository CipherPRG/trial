# Challenge: The Alternative Constructor (Class Method)

# --- Problem Statement ---
# Add a class method to your `BankAccount` class that allows you to create
# a new account object directly from a customer data dictionary, rather
# than passing the arguments one by one to `__init__`.

# --- Core OOP Concept ---
# This challenge focuses on CLASS METHODS (`@classmethod`). Your goal is to
# create an "alternative constructor"—a method that provides a different
# way to instantiate an object of your class.

# --- Requirements ---
# 1. Add a class method named `from_customer_record` to your `BankAccount` class.
# 2. This method should accept the class itself (`cls`) as its first argument
#    and a dictionary (`customer_data`) as its second.
# 3. Inside the method, extract the 'name' and 'balance' from the dictionary.
# 4. The method must create and RETURN a new instance of the BankAccount class
#    using the extracted data.

# --- Example Usage ---
# customer_data = {"name": "Jane Doe", "balance": 5000}
# account2 = BankAccount.from_customer_record(customer_data)
#
# # This should print the details of the newly created account
# print(account2)
#
# # Expected Output (assuming you have a __str__ method):
# # Account Owner: Jane Doe, Balance: 5000

# --- Your Code Goes Below ---
# (You'll need your working BankAccount class here first)
class BankAccount:
    def __init__(self,name,account):
        self.name = name
        self.account = account
    def __str__(self):
        return f'The name is {self.name} and the balance is {self.account}'
    @classmethod
    def fromrecord(cls , record):
        name_ = record['name']
        account_ = record['balance']
        return cls(name = name_ , account = account_)      
data1 = {'name':'Pratham' , 'balance':20000}
account1 = BankAccount.fromrecord(data1)
print(account1)