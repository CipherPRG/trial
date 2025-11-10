# --- NumPy Challenge 3: The Gradebook Analyzer ---

# --- Problem Statement ---
# You are given a 2D NumPy array representing a gradebook. Your task is to
# use NumPy's slicing and indexing capabilities to extract specific
# information from this gradebook.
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
# Grades for Student 2: [92 95 88]
# All Science grades: [90 88 95 82]
# Student 0's English grade: 92
# All grades 90 or higher: [90 92 92 95 91]

# --- Your Code Goes Below ---
print("Grades for student 2 : ",grades[2,::])
print("All science grades : ",grades[::,1])
print("Student 0's English grade:",grades[0,2])
x = np.where(grades >= 90)
print("All grades 90 or higher: ",grades[x])
