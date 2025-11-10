# --- NumPy Challenge 5: The High-Performer Analysis ---

# --- Problem Statement ---
# Your task is to first identify the "high-performing" students (those with an
# overall average grade of 90 or higher) and then extract and display only their grades.
#
# Constraint: You must solve this without using any 'for' loops.

# --- Input Data ---
import numpy as np

# Each row is a student, each column is a subject (Math, Science, English)
grades = np.array([
    [85, 90, 92],  # Student 0
    [78, 88, 85],  # Student 1
    [92, 95, 88],  # Student 2
    [88, 82, 91]   # Student 3
])

# --- Expected Output ---
# Average grade for each student: [89.         83.66666667 91.66666667 87.        ]
# Boolean mask for high-performers: [False False  True False]
# Grades of high-performing students:
# [[92 95 88]]

# --- Your Code Goes Below ---
avgg = grades.mean(axis = 1)
print("Average grade for each student: ",avgg)
high = avgg > 90
print("Boolean mask for high-performers: ",high)
print("Grades of high performing students")
print(grades[high])