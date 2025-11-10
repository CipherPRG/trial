# --- Challenge: Read, Modify, and Overwrite a File ---

# --- Problem Statement ---
# You are given an inventory file ('inventory.csv') that lists items and their
# stock quantities. You are also given a dictionary representing recent sales.
# Your task is to write a script that updates the inventory file with the new,
# correct quantities after the sales have been accounted for.

# --- Core Concepts ---
# This challenge is a complete data processing cycle:
# 1. Read an entire file into a dictionary (in-memory database).
# 2. Modify that dictionary's data based on new information.
# 3. Write the updated data from the dictionary back to the original file,
#    overwriting the old content.

# --- Input File ('inventory.csv') ---
# Apples,50
# Oranges,30
# Milk,20
# Bread,40

# --- Sales Data (provided in your script) ---
sales_data = {
    "Apples": 5,
    "Milk": 2
}

# --- Expected Final State of 'inventory.csv' (after running your script) ---
# Apples,45
# Oranges,30
# Milk,18
# Bread,40

# --- Your Code Goes Below ---
import os 
os.chdir('E:\\')
with open('data_entry.txt','r') as f1:
    old = {}
    for f in f1:
        e = f.strip()
        w = e.split(',')
        name = w[0]
        price_str = w[1]
        price = float(price_str)
        old.setdefault(name,price)
    for item, qty in sales_data.items():
        if item in old:
            old[item] -= qty 

print('Final is : \n',old)
with open('data_entry.txt','w') as f2:
    for keys , values in old.items():
        f2.write(f'{keys},{values}\n')

