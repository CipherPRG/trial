# --- NumPy Challenge 6: The Grade Normalizer ---

# --- Problem Statement ---
# Your task is to take the `grades` array and normalize all of its values to a
# range between 0 and 1 using the Min-Max scaling formula.
#
# Constraint: You must solve this without using any 'for' loops.

# --- Input Data ---
import numpy as np

# Each row is a student, each column is a subject (Math, Science, English)
grades = np.array([
    [85, 90, 92],
    [78, 88, 85],
    [92, 95, 88],
    [88, 82, 91]
])

# --- Expected Output ---
# Minimum grade: 78
# Maximum grade: 95
# Normalized grades:
# [[0.41176471 0.70588235 0.82352941]
#  [0.         0.58823529 0.41176471]
#  [0.82352941 1.         0.58823529]
#  [0.58823529 0.23529412 0.76470588]]

# --- Your Code Goes Below ---

mini = np.min(grades)
maxi = np.max(grades)
norma = (grades-mini)/(maxi-mini)
print("Minimum grade: ",mini)
print("Maximum grade: ",maxi)
print("Normalised grades : \n",norma)
