# --- Pandas Challenge 4: The Supercar Brand Analysis ---

# --- Problem Statement ---
# Your task is to generate a summary report that shows key performance and market
# statistics for each car manufacturer ('Make') using a single, powerful aggregation.
#
# Constraint: You must solve this using one .groupby() and one .agg() call.

# --- Prerequisite ---
# Make sure your 'supercars.csv' file is in the same folder as this script.

# --- Input Data ---
import pandas as pd
import numpy as np
import os 
# --- Your Code Goes Below ---
os.chdir('E:\\Python')
pd1 = pd.read_csv('Supercars.csv')
print(pd1)
rules = {'Engine_HP':'mean','Price_USD':'max','Model':'value_counts'}
summary = pd1.groupby('Make').agg(rules)

