# --- NumPy Challenge 4: The Gradebook Statistics Report ---

# --- Problem Statement ---
# You are given the 2D NumPy array representing a gradebook. Your task is to
# use NumPy's statistical functions to calculate and print a summary report.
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
# --- Gradebook Analysis ---
# Overall Average Grade: 87.9166...
# Highest Grade in Class: 95
# Lowest Grade in Class: 78
#
# Average Grade Per Student: [89.         83.666...  91.666...  87.        ]
# Average Grade Per Subject: [85.75       88.75       89.        ]

# --- Your Code Goes Below ---

print("--- Gradebook Analysis ---")
print("Overall Average Grade: ",grades.mean())
print("Highest grade in class : ",grades.max())
print("Lowest grade in class : ",grades.min())
print("Average grade per subject : ",grades.mean(axis = 1))
print("Average grade per subejct : ",grades.mean(axis = 0))
