"""Write a function reverse_string(s) that reverses a given string using only stack operations.

❗Constraints:
You cannot use slicing like s[::-1]

You must simulate stack behavior:

Push each character

Then pop them off in reverse"""
def reverse_string(s):
    stack = []
    s2 = ''
    stack.append(s)
    for i in range(len(stack)):
        s2 += stack.pop()
    s2.reverse()
    return s2
s = 'Pratham'
print(reverse_string(s))

