# --- Challenge: Processing a Corrupted Data File ---

# --- Problem Statement ---
# You are given a text file ('scores.txt') that contains player scores.
# The file is messy and includes comments (lines starting with '#'),
# blank lines, and lines where the score is not a valid number.
# Your task is to write a robust script that can parse this file,
# ignore the bad data, and correctly identify the player with the highest score.

# --- Core Concepts ---
# This challenge combines:
# 1. File Handling: Using 'with open()' to safely read a file line by line.
# 2. String Manipulation: Using '.strip()' and '.split()' to parse each line.
# 3. Error Handling: Using a 'try-except' block to handle lines with invalid scores
#    without crashing the program.
# 4. Data Storage: Using a dictionary to store the valid player scores.

# --- Requirements ---
# 1. Create a file named 'scores.txt' and paste the sample data into it.
# 2. Your script should read the file line by line.
# 3. It must ignore any line that is blank or starts with a '#'.
# 4. For each valid line, it should split the line into a name and a score.
# 5. It must use a 'try-except' block to handle cases where the score is not a
#    valid integer. If a score is invalid, your script should print a warning
#    message and skip to the next line.
# 6. After reading the whole file, it should print the name of the player with the
#    highest score and what their score was.

# --- Example Output ---
# Warning: Skipping invalid score for player David.
# The player with the highest score is Eve with 300 points.

# --- Your Code Goes Below ---
# No need for the os module for this task.

scores = {}

# Use 'with open' for safe, automatic file closing.
try:
    with open('corrupt.txt', 'r') as file:
        for line in file:
            cleaned_line = line.strip()
            
            # Your logic for skipping blank/comment lines is perfect.
            if not cleaned_line or cleaned_line.startswith('#'):
                continue
            
            # --- THE CRITICAL FIX ---
            # Split by comma, not whitespace.
            parts = cleaned_line.split(',')
            
            if len(parts) != 2:
                print(f"Warning: Skipping malformed line: '{cleaned_line}'")
                continue
            
            name, score_str = parts[0].strip(), parts[1].strip()
            
            # Your try-except block for handling non-numeric scores is perfect.
            try:
                score = int(score_str)
                scores[name] = score
            except ValueError:
                print(f"Warning: Skipping invalid score  for player {name}.")
                continue

# Add a specific exception for a missing file.
except FileNotFoundError:
    print("Error: The file 'corrupt.txt' was not found.")


# Your logic for finding the best player is excellent and very Pythonic.
if scores:
    best_player = max(scores, key=scores.get)
    highest_score = scores[best_player]
    print(f"The player with the highest score is {best_player} with {highest_score} points.")
else:
    print("No valid scores were found in the file.")

