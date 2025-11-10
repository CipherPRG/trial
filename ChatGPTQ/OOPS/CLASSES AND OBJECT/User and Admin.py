# Challenge 2: Inheritance with User Roles

# --- Problem Statement ---
# Create a system for managing different types of users in an application.
# You will have a general base class for a `User` and a more powerful `Admin`
# class that has all the abilities of a normal user plus additional privileges.

# --- Core OOP Concept ---
# This challenge focuses on INHERITANCE. Your goal is to create a specialized
# child class (`Admin`) that inherits the attributes and methods of a general
# parent class (`User`), allowing you to reuse code and build a logical hierarchy.

# --- Requirements ---
# 1. Create a base `User` class with an `__init__` method that sets a `username`.
# 2. Add a `post_message(message)` method to the `User` class. When called, it
#    should print a message like: "{username} posted: {message}".
# 3. Create an `Admin` class that inherits from the `User` class.
# 4. Add a new, unique method to the `Admin` class called `delete_user_post(user_to_censor)`.
#    This method should accept another `User` object as an argument and print a
#    message like: "Admin {self.username} deleted a post from {user_to_censor.username}".

# --- Example Usage ---
# user1 = User("Alice")
# admin1 = Admin("BobTheAdmin")
#
# user1.post_message("Hello, this is my first post!")
# # Expected: Alice posted: Hello, this is my first post!
#
# admin1.post_message("System maintenance will occur at midnight.")
# # Expected: BobTheAdmin posted: System maintenance will occur at midnight.
#
# admin1.delete_user_post(user1)
# # Expected: Admin BobTheAdmin deleted a post from Alice

# --- Your Code Goes Below ---
class user:
    def __init__(self , username):
        self.username = username
    def post_message(self , message):
        self.message = message
        print(f'{self.username} posted : {message}')
class admin(user):
    def delete_post(self,post_remove):
        print(f'{self.username} deleted a post from {post_remove.username}')
user1 = user('first')
user1.post_message('Hello!')
admin1 = admin('mod')
admin1.post_message("Im da boss")
admin1.delete_post(user1)

        