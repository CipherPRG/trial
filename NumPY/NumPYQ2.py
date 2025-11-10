# --- NumPy Challenge 2: The Data Generator ---

# --- Problem Statement ---
# Your task is to generate a set of data points for a simple mathematical function.
# You will create an array of 'x' values and then calculate the corresponding 'y'
# values for the function y = x^2. You must use NumPy's built-in array
# creation functions and vectorization.

# --- Core Concepts ---
# 1. Array Creation: Using np.arange() to create a sequence of numbers.
# 2. Vectorization: Applying a mathematical operation (squaring) to an
#    entire array at once.
# 3. Multi-dimensional Arrays: Using np.zeros() to create a 2D array.

# --- Expected Output ---
# X values: [0 1 2 3 4 5 6 7 8 9]
# Y values (X^2): [ 0  1  4  9 16 25 36 49 64 81]
# Data container shape: (2, 5)

# --- Your Code Goes Below ---

import numpy as np
n1 = np.arange(10)
n2 = np.square(n1)
n3 = np.zeros((2,5))
print("X values are : ",n1)
print("Y values are : ",n2)
print(np.shape(n3))