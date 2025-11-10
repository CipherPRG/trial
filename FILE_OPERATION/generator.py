# --- Challenge: The Memory-Efficient Log Analyzer ---

# --- Problem Statement ---
# You need to process a potentially huge log file and extract only the lines
# that contain the word "ERROR". To avoid running out of memory, you must
# use a generator that processes the file line by line without loading it
# all into memory at once.

# --- Core Concepts ---
# This challenge focuses on:
# 1. Generators: Creating a generator function using the 'yield' keyword.
# 2. Memory Efficiency: Understanding the "lazy" nature of generators.
# 3. File Handling: Combining generators with file reading.

# --- Sample Input File ('big_log_file.txt') ---
# INFO: System starting up...
# DEBUG: Connecting to database.
# ERROR: Failed to connect to database.
# INFO: Retrying connection...
# WARNING: High memory usage detected.
# ERROR: User authentication failed for user 'admin'.

# --- Expected Output ---
# Found error: ERROR: Failed to connect to database.
# Found error: ERROR: User authentication failed for user 'admin'.
# Total errors found: 2

# --- Your Code Goes Below ---
import os 
os.chdir('E:\\')
def extract(filepath):
    with open(filepath, 'r') as f1:
        while True:
            g = f1.readline()
            if not g:
                break
            if 'ERROR' in g:
                yield f'Found Error : {g.strip()}'
            
count = 0 
for g in extract('big_log_file.txt'):
    print(g)
    count+=1
print("Total erros found : ",count)
