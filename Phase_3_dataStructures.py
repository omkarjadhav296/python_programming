task = [ 
        "Check email",
        "Call mom"
        ]

# append() method is used to add an element to the end of the list:
task.append("Buy milk")
print(task)

# insert() method is used to add an element at a specific position in the list:
task.insert(0, "Wake up")
print(task)

# pop() method is used to remove an element from the list: 
# default removes the last element if no index is specified. 
# If an index is provided, it removes and returns the element at that index.
task.pop(0) # removes the element at index 1, which is "Check email
print(task)

# remove() method is used to remove an element by value: 
# default removes the first occurrence of the specified value. 
# If the value is not found, it raises a ValueError.
task.remove("Call mom")
print(task)

print("\n"+
      "="*40+
      "\n"+"LIST as a Stack\n"+ 
      "=" *40+
      "\n"
    )

"""
Stacks are a fundamental data structure in computer science that follow the 
Last-In, First-Out (LIFO) principle. This means that the last element added 
to the stack is the first one to be removed. Stacks are commonly used in various 
applications, such as function call management, expression evaluation, and undo 
and redo mechanisms in software.
"""

# Problem:1
stack = []

# Push elements onto the stack
stack.append("Page 1")
stack.append("Page 2")
stack.append("Page 3")
print(f"Stack after pushes: {stack}")

# Pop elements from the stack (Last-In, First-Out)
last_page = stack.pop()
print(f"Popped element: {last_page}")
print(f"Stack after pop: {stack}")

# Problem:2
# Create an empty list called history
history = []

# Visit pages: Append "google.com", then "github.com", then "stackoverflow.com"
history.append("google.com")
history.append("github.com")
history.append("stackoverflow.com")

# Go back: User hits the back button! Use .pop() to remove the last page and save it to a variable called last_visited
last_visited = history.pop()

# Print last_visited and the remaining history
print(f"Last visited: {last_visited}")
print(history)


print("\n"+
      "="*40+
      "\n"+"LIST as a Queue\n"+ 
      "=" *40+
      "\n"
    )

"""
Queues are another fundamental data structure in computer science that follow the 
First-In, First-Out (FIFO) principle. This means that the first element added to 
the queue is the first one to be removed. Queues are commonly used in various
applications, such as task scheduling, breadth-first search algorithms, and
managing requests in web servers. the queue is the first one to be removed.

The Catch: Standard Python lists are slow for this. Adding to the end is fast, 
but removing from the front (index 0) forces Python to shift every other item 
over one spot.

To fix this, we use a special tool designed for speed: deque (pronounced "deck") 
from the collections library.
"""

from collections import deque

# Problem:3
queue = deque()
print(f"Initial queue: {list(queue)}")

# Enqueue elements (add to the right end)
queue.append("Task 1")
queue.append("Task 2")
queue.append("Task 3")
print(f"Queue after enqueuing: {list(queue)}")

# Dequeue elements (remove from the left end)
dequeued_task = queue.popleft()
print(f"Dequeued task: {dequeued_task}")
print(f"Queue after dequeuing: {list(queue)}")




print("\n"+
      "="*40+
      "\n"+"LIST Comprehension\n"+ 
      "=" *40+
      "\n"
    )

"""
List comprehensions are a concise and powerful way to create new lists in Python.
They provide a more readable and efficient way to generate lists by applying an
expression to each item in an existing iterable (like a list, tuple, or range)
and optionally filtering items with a condition. The basic syntax of a list comprehension is:

[expression for item in iterable if condition]
"""

# Problem:4
names = ["alice", "bob", "charlie"]
# upper_names = []
# for name in names:
#     upper_names.append(name.upper())

# List comprehension version:
upper_name= [name.upper() for name in names]
print(f"Original names: {names}")
print(f"Upper case names: {upper_name}")

# Problem:5
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

# This line creates a range object that generates numbers from 0 to the number of columns in the matrix minus 1
# len(matrix[0]) gets the length of the first row, which represents the number of columns in the matrix
# range() then creates a sequence of column indices that can be used to iterate through each column position
# For a 3x3 matrix like the one above, this would generate range(0, 3) which produces [0, 1, 2]

print ("Length of matrix is",range(len(matrix[0]))) #output: Length of matrix is range(0, 3) 
# what this means is that we have 3 columns in our matrix, and the indices for those columns are 0, 1, and 2. 
# This range object can be used in a loop or comprehension to access each column of the matrix by its index.


"""
# Pseudo code for matrix transposition using nested list comprehension:
# 
# ALGORITHM: Matrix Transpose
# INPUT: matrix (2D list with rows and columns)
# OUTPUT: transposed_matrix (2D list where rows become columns and columns become rows)
# 
# STEP 1: Determine the number of columns in the original matrix
#         column_count = length of first row in matrix
# 
# STEP 2: For each column index from 0 to (column_count - 1):
#         STEP 2a: Create a new row by collecting elements from that column position
#         STEP 2b: For each row in the original matrix:
#                  Extract the element at current column index
#         STEP 2c: Combine all extracted elements into a new row
# 
# STEP 3: Combine all new rows to form the transposed matrix
# 
# EXAMPLE:
# Original matrix: [[1,2,3], [4,5,6], [7,8,9]]
# Column 0: [1,4,7] (first element from each row)
# Column 1: [2,5,8] (second element from each row)  
# Column 2: [3,6,9] (third element from each row)
# Result: [[1,4,7], [2,5,8], [3,6,9]]
"""


matrix_transpose= [
 
 [row[i] for row in matrix] for i in range(len(matrix[0]))
        # This is a nested list comprehension that transposes a matrix (swaps rows and columns)

        # Operations performed:
        # 1] Outer comprehension: for i in range(len(matrix[0])) - iterates through column indices (0, 1, 2)
        # 2] Inner comprehension: [row[i] for row in matrix] - for each column index i, extracts element 
        # at position i from each row 
        # 3] Result: creates new rows where each new row contains elements from the same column position 
        #    of the original matrix
]



print("Original matrix:")
for row in matrix:
    print(row)

print("Transposed matrix:")
for row in matrix_transpose:
    print(row)





print("\n"+
      "="*40+
      "\n"+"TUPLES PACKING AND UNPACKING\n"+ 
      "=" *40+
      "\n"
    )

"""
1. Tuple Packing
Tuple packing is simply the act of creating a tuple. When you separate values with commas, 
Python automatically "packs" them together into a single tuple object.

2. Sequence Unpacking
This is where the magic happens. Unpacking allows you to take a sequence (like a tuple or a list)
and distribute its elements into individual variables in a single line of code.

The Rule: The number of variables on the left must match the number of items in the sequence on the right.
"""

# Problem:6
# Tuple packing
point = 3, 4
print(f"Packed tuple: {point}")

# Sequence unpacking
x, y = point
print(f"Unpacked values: x={x}, y={y})")

# Problem:7
row = (101, "John Doe", "john@email.com", "555-0199", "NY", "USA")

Id, name, *contact_info, country = row
print(f"ID: {Id}")
print(f"Name: {name}")
print(f"Contact Info: {contact_info}")
print(f"Country: {country}")





print("\n"+
      "="*40+
      "\n"+"SETS:\n"+ 
      "=" *40+
      "\n"
    )

'''
Sets are an unordered collection of unique elements. They are useful for storing
data that should not contain duplicates and for performing mathematical operations like
union, intersection, and difference. Sets are defined using curly braces {} or the set() constructor.

'''
# Problem:8

list_a = ["Alice", "Bob", "Charlie", "Alice"]
list_b = ["Charlie", "David", "Eve", "Bob"]

Set_a = set(list_a)
Set_b = set(list_b)

unique_guest= Set_a.union(Set_b)
print(f"The unique guests are:{unique_guest}")



print("\n"+
      "="*40+
      "\n"+"DICTIONARIES\n"+ 
      "=" *40+
      "\n"
    )


'''
Dictionaries are a collection of key-value pairs where each key is unique. 
They are used to store and retrieve data efficiently based on keys. 
Dictionaries are defined using curly braces {} with key-value pairs separated by colons (:).

'''

# Problem:9
inventory = {
    "apples": 10,
    "bananas": 5,
    "oranges": 0,
    "grapes": 12
}


inventory["apples"]= inventory["apples"]+ 5
print(f"Updated inventory: {inventory}")

inventory["pinepples"]= 7
print(f"Inventory after adding pineapples: {inventory}")

del inventory["oranges"]
print(f"Inventory after deleting oranges: {inventory}")


print("\n"+
      "="*40+
      "\n"+"LOOPING TECHNIQUES\n"+ 
      "=" *40+
      "\n"
    )

'''
LOOPING TECHNIQUES:
Looping techniques in Python include various methods to iterate over data structures such as 
lists, dictionaries, sets, and tuples. Common looping techniques include:
1. For Loops: Used to iterate over a sequence (like a list or range).
2. While Loops: Used to repeat a block of code as long as a condition is true.
3. Nested Loops: A loop inside another loop, useful for iterating over multi-dimensional data structures.
4. Looping with Enumerate: Provides both the index and the value when iterating over a sequence.
5. Looping with Zip: Allows you to iterate over multiple sequences in parallel.
6. Looping with Items: Used to iterate over key-value pairs in a dictionary.
'''

# Problem:10- Looping through dictionary items
'''
looping through dictionary items using the .items() method allows you to access both 
the keys and values of a dictionary in a single loop. normal iteration over a dictionary
only gives you the keys. By using .items(), you can unpack each key-value pair directly
'''
student_grades = {
    "Alice": 90,
    "Bob": 85,
    "Charlie": 92,
    "David": 30,
    "Eve": 28,
    "Frank": 88
}

for name, grade in student_grades.items():
    if grade >= 75:
        print(f"{name} has passed with a score of {grade} with distinction.")
    else:
        print(f"{name} has failed with a score of {grade}.")
    


# Problem:11- Looping with enumerate

'''
Looping with enumerate allows you to access both the index and the value of items in a sequence.
This is particularly useful when you need to keep track of the position of items while iterating.
The enumerate() function adds a counter to an iterable and returns it as an enumerate object.
The most common use case is when you want to print the index along with the value of each item.
'''

fruits = ["apple", "banana", "cherry", "date"]

for index, fruit in enumerate(fruits):
    print(f"Index {index}: {fruit}")


# 2- Looping with enumerate and start parameter
racers = ["Hamilton", "Verstappen", "Leclerc"]

# for racers in enumerate(racers, start=1):
#     print(f"Position {racers[0]}: {racers[1]}")

for position, racer in enumerate(racers, start=1):
    print(f"Position {position}: {racer}")



# 3- More on conditional statements in loops
# in() and not in()- used to check if an element exists in a sequence (list, tuple, string, etc.)
# Example: Check if a number is in a list of numbers 
# Problem:12- Check if numbers are even or odd using in() and not in()
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

for index, num in enumerate(numbers):
    if num % 2 == 0:
        print(f"{index},{num} is even.")
    else:
        print(f"{index}-{num} is odd.")



# Problem: 13 not in example- Check if certain words are in a list of words 
words = ["apple", "banana", "cherry", "date"]
search_words = ["banana", "date", "fig", "grape"]
for w in search_words:
    if w not in words:
        print(f"{w} is not in the list.")
    else:
        print(f"{w} is in the list.")


# Problem: 14- Using in() and not in() with strings
# Let's combine in and sequence comparison.
'''
Create a list of banned passwords: banned = ["password", "123456", "admin"].
Define a user's choice: user_pass = "admin".
The Check: Write an if statement using in to see if user_pass is in the banned list.
If it is, print "Weak password!".
If not, print "Password accepted.".
Bonus: Add a check to ensure the password is at least 6 characters long using len()
'''
banned = ["password", "123456", "admin"]
user_pass = "admin"


if user_pass in banned:
    print("Weak password!")
else:
    if len(user_pass) >= 6:
        print("Password accepted.")
    else:
        print("Password too short.")

