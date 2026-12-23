# ===================================
# Slicing and Comprehension:
# LIST COMPREHENSION DETAILED EXPLANATION:
# List comprehension is a concise way to create lists in Python using a single line of code
 
# Basic Syntax: [expression for item in iterable]
# With condition: [expression for item in iterable if condition]
# With if-else: [expression_if_true if condition else expression_if_false for item in iterable]
# ===================================

myList = [10, 20, 30, 40, 50, 60]
print(myList[0:len(myList):2])

# Example 1: Create a list of squares
squares = [x**2 for x in range(1, 6)]  # Result: [1, 4, 9, 16, 25]

# Example 2: Filter even numbers from a list
evens = [x for x in myList if x % 2 == 0]  # Result: [10, 20, 30, 40, 50, 60]

# Example 3: Transform elements with condition
doubled_if_even = [x*2 if x % 2 == 0 else x for x in range(1, 6)]  # Result: [1, 4, 3, 8, 5]

# Example 4: Nested list comprehension (2D list)
matrix = [[i*j for j in range(1, 4)] for i in range(1, 4)]  # Result: [[1,2,3], [2,4,6], [3,6,9]]

# Example 5: List comprehension with string manipulation
words = ['hello', 'world', 'python']
uppercase_words = [word.upper() for word in words]  # Result: ['HELLO', 'WORLD', 'PYTHON']

# Benefits of list comprehension:
# 1. More readable and concise than traditional for loops
# 2. Generally faster execution
# 3. Returns a new list without modifying the original
# 4. Can replace map() and filter() functions in many cases

DList= [[i*j for i in range(1,4)] for j in range(1,4)]
print(DList)


# # Example: Find Trace of a Matrix:
# # The trace of a matrix is the sum of elements on the main diagonal (where i == j)
# # For a matrix created by i*j, we need to sum elements where row index equals column index
# # Calculate trace: sum of diagonal elements where i == j
# trace = sum([i*i for i in range(1, 6)])
# print(f"Trace of the matrix: {trace}")


# # Example: Find the sum of all elements in the matrix
# total_sum= sum([i*j for i in range(1,6) for j in range(1,6)])
# print(f"Total sum of all elements in the matrix: {total_sum}")


# # Example 6: Flatten a 2D list using list comprehension
# flattened_list = [element for sublist in DList for element in sublist]

# # Example 7: Create a list of tuples (number, square) for numbers 1 to 5
# number_square_tuples = [(x, x**2) for x in range(1,5)]
# print(f"List of tuples:", number_square_tuples)

# explain transpose of a matrix using list comprehension
# Transpose of a matrix is obtained by swapping rows with columns.
transpose = [[DList[j][i] for j in range(len(DList))] for i in range(len(DList[0]))]

import numpy as np
array_t= np.array(transpose)
print(array_t.T)
