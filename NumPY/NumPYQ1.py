# --- NumPy Challenge 1: The Shopping Cart Calculator ---

# --- Problem Statement ---
# You are given the quantities of items in a shopping cart and their corresponding prices.
# Your task is to use the power of NumPy's vectorization to calculate the total
# cost of the shopping cart.
#
# Constraint: You must solve this without using any 'for' loops.

# --- Input Data ---
quantities = [2, 5, 1, 3]
prices = [0.50, 0.25, 0.75, 1.00]

# --- Expected Output ---
# Line item costs: [1.   1.25 0.75 3.  ]
# Total cart cost: 6.0

# --- Your Code Goes Below ---

# 1. Import the NumPy library.

# 2. Convert the 'quantities' and 'prices' lists into NumPy arrays.

# 3. Multiply the two arrays together to get the line item costs.

# 4. Sum the result to get the total cost.

# 5. Print your final results.
import numpy as np
n1 = np.array(quantities)
n2 = np.array(prices)
n2 *= n1
print("Line item costs : ",n2)
s = sum(n2)
print("Total cart costs : ",s)
