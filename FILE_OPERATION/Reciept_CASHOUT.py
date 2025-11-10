# --- Challenge: The Receipt Generator Script (The "Cashier") ---

# --- Problem Statement ---
# This script acts as the automated "cashier." Its job is to read a price
# database from 'prices.csv' and a shopping list from 'shopping.txt',
# and then generate a final, formatted receipt in a new file named 'receipt.txt'.

# --- Core Concepts ---
# This challenge focuses on:
# 1. Reading Multiple Files.
# 2. Using a Dictionary as an in-memory database.
# 3. Handling Potential Errors (like a missing price file or an item not in the database).

# --- Input File 1 ('prices.csv') ---
# Milk,2.50
# Bread,2.00
# Apples,4.50

# --- Input File 2 ('shopping.txt') ---
# Milk
# Apples
# Onions

# --- Expected Output File ('receipt.txt') ---
# --- RECEIPT ---
# Milk: $2.50
# Apples: $4.50
# Onions: Price Not Found
# ---------------

# --- Your Code Goes Below ---
import os
os.chdir('E:\\')
try:
    f1 = open('data_entry.csv','r')
    database = {}
    f2 = open("shopping list.txt")
    f3 = open('reciept.txt','w')
    for i in f1:
        p = i.strip()
        r = p.split(',')
        name = r[0]
        price = r[1]
        r1 = float(price)
        database.setdefault(name,r1)
    print(database)
    f3.write('----RECIEPT----\n')
    for n in f2:
        stripped = n.strip()
        if stripped == '':
            continue
        if stripped not in database:
            f3.write(f'{stripped},price not found\n')
        else:
            f3.write(f"{stripped}: {database[stripped]}\n")
    f3.write('---------------------------------')
    f1.close()
    f2.close()
    f3.close()
except FileNotFoundError:
    print("The file ur trying to open doesnt exist")
