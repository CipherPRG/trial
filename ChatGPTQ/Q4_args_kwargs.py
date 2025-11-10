"""Write a function add_all that accepts any number of positional integers and an optional keyword argument bonus (default is 0). The function should return the sum of all the positional integers plus the bonus.

✅ Example:
python
add_all(1, 2, 3, bonus=5)  → 11
add_all(4, 5)              → 9
📌 Constraints:
Use *args to accept all numbers.

bonus should be an optional keyword argument.

Don’t use built-in sum() if you want to simulate logic yourself."""
def add_all(*args, bonus=0):
    sum = 0
    for i in range(len(args)):
        sum += args[i]
    return sum + bonus
print(add_all(1, 2, 3, bonus=5))  # Should return 11
print(add_all(4, 5))             # Should return 9
"""🚩Problem:
Write a function extract_keywords that accepts any number of keyword arguments. Return a list of all keys whose values are of type str.

✅ Example:
python
Copy
Edit
extract_keywords(name="Alice", age=23, hobby="chess", score=91)
→ ['name', 'hobby']
📌 Constraints:
Use **kwargs to access the keyword arguments.

Return the keys whose corresponding values are str."""
def extract_keywords(**kwargs):
    lst = []
    for key,value in kwargs.items():
        if isinstance(value, str):
            lst.append(key)
    return lst
print(extract_keywords(name="Alice", age=23, hobby="chess", score=91))
# Should return ['name', 'hobby']  ← only keys with string values


