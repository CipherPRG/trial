# --- Challenge: The Price Updater Script (The "Data Acceptor") ---

# --- Problem Statement ---
# This script acts as the tool for the "data acceptor" or "goods receiver."
# Its only job is to ask the user for item names and their fluctuating prices
# for the day, and then save this information to a file named `prices.csv`.
# The script must be robust and handle incorrect user input without crashing.

# --- Core Concepts ---
# This challenge focuses on:
# 1. Infinite Loops: Using `while True` for continuous data entry.
# 2. File Appending: Using 'with open(...)' in 'a' mode to add to a file.
# 3. Robust Error Handling: Using a `try-except` block to catch `ValueError`
#    (for bad number input) and `KeyboardInterrupt` (for Ctrl+C).

# --- Expected File Output in 'prices.csv' ---
# Milk,2.50
# Eggs,3.00
# Apples,4.50
# ...and so on

# --- Your Code Goes Below ---
import os
print("--- Price Database Updater ---")
print("Enter item names and prices. Type 'done' or press Ctrl+C to finish.")

while True:
    try:
        item_name = input("Enter item name: ")
        
        if item_name.lower() == 'done':
            break
        
        price_str = input(f"Enter the price for {item_name}: ")
        float(price_str)
        print(type(price_str))
        os.chdir('E:\\')
        f = open('data_entry.csv','w')
        f.write(f'{item_name},{price_str}\n')

    except ValueError:
        print("!! Invalid price. Please enter a number (e.g., 4.50). Let's try that item again.")

