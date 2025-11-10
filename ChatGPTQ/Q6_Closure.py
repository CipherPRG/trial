# 🔥 Closure Challenge 3: make_power_accumulator
#
# Write a function `make_power_accumulator(n)` that returns a function `accumulate(x)`.
# Each time `accumulate(x)` is called, it should:
#   - Raise `x` to the power of `n`
#   - Add the result to an internal total
#   - Return the *updated* total
#
# You must:
# - Use a closure to retain state
# - Use `nonlocal` to mutate the total
#
# ✅ Example:
# square_acc = make_power_accumulator(2)
# print(square_acc(3))  # 9
# print(square_acc(4))  # 25 (9 + 16)
#
# cube_acc = make_power_accumulator(3)
# print(cube_acc(2))    # 8
# print(cube_acc(3))    # 35 (8 + 27)
def make_power():
    x = 10
    def new():
        nonlocal x 
        x += 1
        return x
    return new
c = make_power()
print(c())
print(c())
# 🚩 Closure + nonlocal Exercise: Accumulator
#
# Write a function `make_accumulator(start)` that creates a closure
# which remembers a running total. Each time you call the closure
# with a number, it adds that number to the total and returns the new total.
#
# Example:
# acc = make_accumulator(10)
# print(acc(5))   # 15
# print(acc(3))   # 18
# print(acc(7))   # 25
#
# 👉 Use `nonlocal` to update the variable inside the closure.
def make_accumulator(x):
    def inner(n):
        nonlocal x
        x += n
        return x
    return inner


# ✍️ Your code here


# ✅ Test Cases
acc = make_accumulator(10)
print(acc(5))   # Expected: 15
print(acc(3))   # Expected: 18
print(acc(7))   # Expected: 25

acc2 = make_accumulator(0)
print(acc2(1))  # Expected: 1
print(acc2(4))  # Expected: 5
# 🚩 Closure + nonlocal Challenge: Counter with Increment & Decrement
#
# Write a function `make_counter(start)` that returns TWO closures:
#   - increment(): increases the counter by 1
#   - decrement(): decreases the counter by 1
#
# Both should remember and update the same internal count variable.
#
# Example:
# inc, dec = make_counter(10)
# print(inc())  # 11
# print(inc())  # 12
# print(dec())  # 11
# print(dec())  # 10
#
# 👉 Use `nonlocal` to update the shared variable.


# ✍️ Your code here
def make_counter(x):
    def incre():
        nonlocal x 
        x += 1
        return x
    def decre():
        nonlocal x
        x -= 1
        return x 
    return incre , decre
# ✅ Test Cases
inc , dec = make_counter(5)
print(inc())   # Expected: 6
print(inc())   # Expected: 7
print(dec())   # Expected: 6
print(dec())   # Expected: 5
