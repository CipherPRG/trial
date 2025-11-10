# --- Challenge: Writing a List to a File ---

# --- Problem Statement ---
# You are given a list of shopping items. Your task is to write a Python script
# that creates a new file named 'shopping.txt' and writes each item from the
# list onto a new, separate line in that file.

# --- Core Concepts ---
# This challenge focuses on:
# 1. File Writing: Using 'with open(...)' in 'w' mode.
# 2. Looping: Iterating through a list.
# 3. String Manipulation: Adding the newline character '\n' to each item
#    to ensure it's written on its own line.

# --- Input Data ---
import os 
shopping_list = ["Milk", "Eggs", "Bread", "Apples"]

# --- Expected Output in 'shopping.txt' ---
# Milk
# Eggs
# Bread
# Apples

# --- Your Code Goes Below ---
os.chdir('E:\\')
f = open('new.txt','w')
for s in shopping_list:
    f.write(f'{s} \n')
f.close()
