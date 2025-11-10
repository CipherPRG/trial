# Create an account (even though the static method doesn't need it)
class BankAccount:
    def __init__(self,name,balance):
        self.name = name
        self.balance = balance
    @staticmethod
    def is_valid_amount(amount):
        if(amount < 0):
            return False
        return True
account = BankAccount("John Doe", 1000)

# Test the static method directly from the class
print(f"Is 100 a valid amount? {BankAccount.is_valid_amount(100)}")
# Expected Output: Is 100 a valid amount? True

print(f"Is -50 a valid amount? {BankAccount.is_valid_amount(-50)}")
# Expected Output: Is -50 a valid amount? False