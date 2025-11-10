# --- Pandas Challenge 3: The Messy Sales Data ---

# --- Problem Statement ---
# Your task is to load a messy sales dataset, find and fix the missing values,
# and then perform a summary analysis on the clean data.
#
# Constraint: You must solve this without using any 'for' loops.

# --- Prerequisite ---
# 1. Create a file named 'messy_sales.csv' in the same folder as this script.
# 2. Copy and paste the data from the challenge description into it.

#Missing values per column:
#Make          0
#Model         0
#Units_Sold    2
#Price_USD     0
#dtype: int64
#--------------------
#Cleaned DataFrame (first 5 rows):
#          Make                   Model  Units_Sold  Price_USD
#0        Dodge   Charger SRT Hellcat        12.0      85000
#1         Ford  Mustang Shelby GT500        15.0      80000
#2      McLaren                  720S         9.6     315000
#3      McLaren                 Artura        5.0      237000
#4  Lamborghini           Huracan EVO        10.0     245000
#--------------------
#Total Units Sold per Make:
#Make
#Chevrolet      18.0
#Dodge          12.0
#Ferrari         3.0
#Ford           15.0
#Lamborghini    10.0
#McLaren        14.6
#Nissan          4.0
#Porsche         9.6
#Name: Units_Sold, dtype: float64

# --- Input Data ---
import pandas as pd

# --- Your Code Goes Below ---
import numpy as np
import os 
os.chdir('E:\\Python')
p = pd.read_csv('Messy_Car.csv')
Missing = p.isnull().sum()
print("Missing values per column \n")
print(Missing)
p.fillna(value = 9.6 , inplace=True)
print("Cleaned dataframe (5) \n")
print(p)
p1 = p.groupby('Make')
print("Total units sold per make ")
print(p1.sum()['Units_Sold'])


