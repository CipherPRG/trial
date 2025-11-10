# --- Pandas Challenge 2: The Employee Data Filter ---

# --- Problem Statement ---
# Your task is to load employee data from a CSV file and use boolean indexing
# to filter the data and find all the employees in the 'Sales' department.
#
# Constraint: You must solve this without using any 'for' loops.

# --- Prerequisite ---
# 1. Create a file named 'employees.csv' in the same folder as this script.
# 2. Copy and paste the following data into it:
#
# Name,Department,Salary
# Alice,Engineering,90000
# Bob,Sales,75000
# Charlie,Engineering,110000
# David,Sales,82000
# Eve,Marketing,68000

# --- Input Data ---
import pandas as pd
import numpy as np
import os
# --- Expected Output ---
# Original DataFrame:
#         Name   Department  Salary
# 0      Alice  Engineering   90000
# 1        Bob        Sales   75000
# 2    Charlie  Engineering  110000
# 3      David        Sales   82000
# 4        Eve    Marketing   68000
#
# Sales Team (Name and Salary):
#     Name  Salary
# 1    Bob   75000
# 3  David   82000

# --- Your Code Goes Below ---
os.chdir('E:\\Python')
df1 = pd.read_csv('Employee.csv')
print(df1)
print("Sales Team (Name and Salary): \n")
print(df1.loc[[1,3]])
df2 = df1.set_index('Department')
Sales_Team = df2.loc['Sales']
print(Sales_Team)



