# ✅ Question:
# Given a list of words, create a new list using list comprehension that includes
# only the words with more than 4 letters, converted to uppercase.
#
# Example:
# Input: ["cat", "banana", "dog", "elephant"]
# Output: ["BANANA", "ELEPHANT"]
ls1 = ["cat", "banana", "dog", "elephant"]
ls2 = [word.upper() for word in ls1 if len(word) > 4]
print(ls2)
ls3 = [word.upper() if len(word) > 4 else word.lower() for word in ls1]
print(ls3)
"""You have a list of (name, age) tuples:

python
Copy
Edit
people = [("Alice", 25), ("Bob", 17), ("Charlie", 30)]
Use list comprehension to get a list of names, but only for people aged 18 or older."""
people = [("Alice", 25), ("Bob", 17), ("Charlie", 30)]
ppl2 = [print(word) for word in people if word[1] > 18]
# ✅ Question:
# Given a list of (name, age) tuples, use a list comprehension to create a new list
# that contains strings in the format "Name is Age" — but only for people aged 18 or older.
#
# Input:
people = [("Alice", 25), ("Bob", 17), ("Charlie", 30)]

# Expected output:
# ["Alice is 25", "Charlie is 30"]
#
# ✅ Use:
# - A list comprehension
# - Tuple unpacking
# - A conditional (age >= 18)
# - String formatting (f-string or similar)
def test():
    return [f'{name} is {age}' for (name , age) in people if age > 18]
print(test())
# ✅ Question:
# Given a list of items (with some duplicates), use set comprehension
# to create a set of unique items that have more than 5 letters.

items = ["apple", "banana", "apple", "orange", "banana", "grape"]

# ✅ Your Task:
# Use set comprehension to create a set of all unique words
# that are longer than 5 characters.

# ✅ Expected Output:
# {"banana", "orange"}

# 👉 Write your set comprehension below:
result = {word for word in items if len(word) > 5}
print(result)
# ✅ Question:
# You are given two sets of fruits:
a = {"apple", "banana", "cherry"}
b = {"banana", "dragonfruit", "apple"}

# ✅ Task:
# Use set operations to print the following:

# 1. Items common to both sets (intersection)
# 2. All unique items from both sets combined (union)
# 3. Items that are in 'a' but NOT in 'b' (difference)
# 4. Items that are in ONLY ONE of the sets (symmetric difference)

# ❗ Use set operators like &, |, -, ^ to solve.
# Fill in the print statements below:
c = {word for word in a if word in b}
d = {word for word in a | b}
e = {word for word in a if word not in b}
f = {word for word in a if word not in b}
g = {word for word in b if word not in a}
h = f |g


print("1. Intersection:",c)
print("2. Union:",d)
print("3. Difference (a - b):",e)
print("4. Symmetric Difference:",h)
# ✅ Question:
# Use dict comprehension to map each name to its length

names = ["Alice", "Bob", "Charlie"]

# Expected Output:
# {
#   "Alice": 5,
#   "Bob": 3,
#   "Charlie": 7
# }

# 👉 Your code:
result = {name : len(name) for name in names}
print(result)
# ✅ Question:
# You’re given two lists — names and labels.
# Create a dictionary that maps each name to its label.

names = ["Alice", "Bob", "Charlie"]
labels = [0, 1, 0]

# ✅ Expected Output:
# {
#   "Alice": 0,
#   "Bob": 1,
#   "Charlie": 0
# }

# 👉 Your task:
# Use dict comprehension with zip() to map names to labels

resul2 = {name : label for name , label in zip(names,labels)}
print(resul2)
# ✅ Challenge:
# Given a dictionary mapping names to labels,
# create a new dictionary that reverses the keys and values.

# Input:
resul2 = {'Alice': 0, 'Bob': 1, 'Charlie': 0}

# Expected Output:
# {0: 'Charlie', 1: 'Bob'}  ← last one with label 0 wins

# 👉 Your code:
reversed_dict = {v : k for k , v in resul2.items()}
print(reversed_dict)








