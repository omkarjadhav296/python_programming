# ====================================     
# OPENING A FILE:
# File opening in Python is done using the built-in open() function
# The open() function returns a file object that allows you to read from or write to a file

# Basic syntax: open(filename, mode, encoding)
# - filename: path to the file (string)
# - mode: specifies how the file should be opened (read, write, append, etc.)
# - encoding: character encoding (optional, but recommended for text files)

# Common file modes:
# 'r' - Read mode (default): Opens file for reading, error if file doesn't exist
# 'w' - Write mode: Opens file for writing, creates new file or overwrites existing
# 'a' - Append mode: Opens file for appending, creates file if it doesn't exist
# 'r+' - Read and write mode: Opens file for both reading and writing
# 'b' - Binary mode: Used with other modes (e.g., 'rb', 'wb') for binary files
# ====================================

# # Example 1: Opening a file for reading
# file = open('example.txt', 'r', encoding='utf-8')
# content = file.read()
# file.close()  # Always close the file when done

# # Example 2: Opening a file for writing
# file = open('output.txt', 'w', encoding='utf-8')
# file.write('Hello, World!')
# file.close()

  
# # Example 3: Best practice - Using 'with' statement (context manager)
# # This automatically closes the file even if an error occurs
# with open('example.txt', 'r', encoding='utf-8') as file:
#     content = file.read()
#     # File is automatically closed after this block

# # Example 4: Opening a file for appending
# with open('log.txt', 'a', encoding='utf-8') as file:
#     file.write('New log entry\n')

# # Example 5: Opening a binary file (like images, videos)
# with open('image.jpg', 'rb') as file:
#     binary_data = file.read()

# # Example 6: Reading file line by line
# with open('data.txt', 'r', encoding='utf-8') as file:
#     for line in file:
#         print(line.strip())  # strip() removes trailing newline characters



# reading JSON Files:
import json

data = {"name": "Asha", "skills": ["python", "sql"], "active": True}

# Write to JSON file:
# dump takes a Python object (dict, list, etc.) and "dumps" it out as JSON text into a file.
with open("data.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False)
    print(f"dumped_json {f}")

# Read from JSON file:
with open("data.json", 'r', encoding='utf-8') as f:
    loaded = json.load(f)
    print(f"loaded_json {loaded}")

# # With pandas
# import pandas as pd

# df = pd.read_json("data.json", lines=True)
# print(df)
# df.to_json("data.json", orient="records", lines=True)
# print(df)



