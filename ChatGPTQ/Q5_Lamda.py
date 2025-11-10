#A lamda function is a function in which basically instead of using the whole function definition we just do it in a single line
"""
Like 
def add(arguments):
    return expression
Lamda function:
Lamda agruments: expression
its only one line basically limited use cant be used like multiple function return statement"""
# 🚩 Question: Sort List of Words by Length
# You are given a list of strings. 
# Write a one-line expression using sorted() and a lambda function 
# to return a new list where the words are sorted by their length.

words = ["zebra", "cat", "elephant", "dog"]

# ✅ Expected Output:
# ['cat', 'dog', 'zebra', 'elephant']

# 🧠 Your Code Here:
sorted_words = sorted(words, key=lambda x:len(x))  # <-- fill in lambda here

print(sorted_words)
# 🚩 Sort a list of strings by the last character of each word

words = ["banana", "apple", "cherry", "date"]

# Expected output: ['banana', 'apple', 'date', 'cherry']  ← sorted by 'a', 'e', 'e', 'y'

word = sorted(words,key=lambda x:x[-1])
print(word)
# 🚩 Use map and lambda to square all numbers in the list

nums = [1, 2, 3, 4, 5]

# Expected: [1, 4, 9, 16, 25]





