# =====================================
# Pandas:
# =====================================
"""
# =====================================
# Basic Data Structure in Pandas:
# =====================================
Pandas provides two types of main data structures:
1. Series: 1D labeled array (like a column in a spreadsheet) with an index (like row labels) 
with homogeneous data (all values same type) 

2. DataFrame: 2D labeled data structure (like a spreadsheet or SQL table)
"""
# =====================================

import pandas as pd
import numpy as np

data = {
    "sensor_id": ["S101", "S102", "S103"],
    "latitude": [18.5204, 19.0760, 28.6139],
    "battery_pct": [95, 78, 12],
    "is_online": [True, True, False]
}


# =======================================
# Indexing
# =======================================
# separate the index from the data
index= pd.DataFrame(data)
print("DataFrame:\n", index)


# Select only columns heading
index_columns = index.columns
print("\nColumns Heading:\n", index_columns)


# Creating a DataFrame by passing Numpy array, with a gidatetime index and labeled columns
dates= pd.date_range("20260201", periods= 6, freq= pd.DateOffset(days=2))
print(dates)

# Numpy representation of data without index or column labels
index_toNumpy= index.to_numpy
print(index_toNumpy)


# =======================================
# SORTING
# =======================================
# sorting the DataFrame by a specific column
sorted_Index= index.sort_index(axis=1, ascending= True)
print(f"Sorted_values by Index \n{sorted_Index}")



# =======================================
# MISSING DATA:
# =======================================
# Generate sample data with missing values
sample_data = {
    "sensor_id": ["S101", "S102", "S103", "S104", "S105"],
    "latitude": [18.5204, np.nan, 28.6139, 22.5726, 19.0760],
    "longitude": [73.8567, 72.8777, np.nan, 88.3639, 72.8777],
    "battery_pct": [95, 78, 12, np.nan, 65],
    "is_online": [True, True, False, True, np.nan],
    "temperature": [25.5, 28.3, np.nan, 30.1, 27.8]
}


df= pd.DataFrame(sample_data)
print("Original DataFrame with NaN values:\n", df)

# Series
# Output will be series with column name as a index and List of values become the values of the series
df_series= pd.Series(sample_data)
print("Original Series:", df_series)

# print datatypes:
print(df_series.dtype)

# to_numpy:
# =====================================
# When to use to_numpy() and why over DataFrame:
# =====================================
# to_numpy() is used when you need to convert pandas DataFrame/Series to a NumPy array
# 
# Reasons to use to_numpy() over DataFrame:
# 1. Performance: NumPy operations are faster for numerical computations
# 2. Compatibility: Many libraries (scikit-learn, TensorFlow, etc.) require NumPy arrays as input
# 3. Memory efficiency: NumPy arrays use less memory than DataFrames
# 4. Mathematical operations: NumPy provides extensive mathematical functions optimized for arrays
# 5. When you don't need labels/indexes: NumPy arrays are simpler when you only need raw data
#
# Example use cases:
# - Machine learning model training (most ML libraries expect NumPy arrays)
# - Matrix operations and linear algebra
# - Statistical computations
# - When passing data to functions that only accept NumPy arrays
# - When you want to remove the overhead of pandas indexing for pure numerical work

# Example: Converting DataFrame to NumPy array
numpy_array = df.to_numpy()
print("\nDataFrame converted to NumPy array:\n", numpy_array)

# Example: Using to_numpy() for a specific column
battery_array = df['battery_pct'].to_numpy()
print("\nBattery column as NumPy array:", battery_array)

# Note: to_numpy() returns the underlying data without index or column labels
# This is useful when you only need the raw values for computation



# =====================================
# Broadcasting Behavior in NumPy and Pandas:
# =====================================
# Broadcasting is a mechanism that allows NumPy and Pandas to perform operations on arrays/DataFrames
# of different shapes without explicitly replicating data.
#
# Key Broadcasting Rules:
# 1. If arrays have different dimensions, the smaller array is "broadcast" across the larger array
# 2. Arrays are compatible when their dimensions are equal OR one of them is 1
# 3. Broadcasting starts from the trailing (rightmost) dimensions and works backward
#
# Benefits of Broadcasting:
# - Memory efficient: No need to create copies of data
# - Faster computation: Operations are vectorized
# - Cleaner code: No need for explicit loops
#
# Common Broadcasting Scenarios:

# Example 1: Scalar broadcasting (scalar applied to entire array)
arr = np.array([[1, 2, 3, 4, 5],
               [1, 2, 3, 4, 5]])
result2= arr + 25 # 25 is broadcasted to [25, 25, 25, 25, 25]
result = arr + 10  # 10 is broadcast to [10, 10, 10, 10, 10]
print("Scalar broadcasting:\n", result2)  # Output: [11, 12, 13, 14, 15]

# Example 2: Broadcasting with 1D array
matrix = np.array([[1, 2, 3],
                   [4, 5, 6],
                   [7, 8, 9]])
row_vector = np.array([10, 20, 30])
result = matrix + row_vector  # row_vector is broadcast to each row
print("\n1D array broadcasting:\n", result)

# Example 3: Broadcasting with column vector
col_vector = np.array([[10],
                       [20],
                       [30]])
result = matrix + col_vector  # col_vector is broadcast to each column
print("\nColumn vector broadcasting:\n", result)

# Example 4: Broadcasting in Pandas DataFrame
df_broadcast = pd.DataFrame({
    'A': [1, 2, 3],
    'B': [4, 5, 6],
    'C': [7, 8, 9]
})

# Add a scalar to entire DataFrame (broadcasts to all elements)
result_df = df_broadcast + 100
print("\nDataFrame scalar broadcasting:\n", result_df)

# Add an array( row) to entire DataFrame (broadcasts to all rows) to entire DataFrame (broadcasts to all elements)
result_df2 = df_broadcast.add(np.array([[10, 20, 30],
                                       [40, 50, 60],
                                       [70, 80, 90],]))
print("\nDataFrame vector broadcasting:\n", result_df2)


# Add a Series to DataFrame (broadcasts across rows)
series_to_add = pd.Series([10, 20, 30], index=['A', 'B', 'C'])
result_df = df_broadcast + series_to_add
print("\nDataFrame Series broadcasting:\n", result_df)

# Example 5: Broadcasting with different shapes
arr1 = np.array([[1], [2], [3]])  # Shape: (3, 1)
arr2 = np.array([10, 20, 30])     # Shape: (3,)
result = arr1 + arr2  # Broadcasts to (3, 3)
print("\nDifferent shapes broadcasting:\n", result)

# Example 6: Broadcasting fails when shapes are incompatible
# arr_incompatible1 = np.array([[1, 2, 3]])  # Shape: (1, 3)
# arr_incompatible2 = np.array([[1], [2]])   # Shape: (2, 1)
# result = arr_incompatible1 + arr_incompatible2  # This would raise ValueError

# Example 7: Practical use case - Normalizing data
data_to_normalize = np.array([[1, 2, 3],
                              [4, 5, 6],
                              [7, 8, 9]])
mean = data_to_normalize.mean(axis=0)  # Mean of each column
std = data_to_normalize.std(axis=0)    # Std of each column
normalized = (data_to_normalize - mean) / std  # Broadcasting mean and std
print("\nNormalized data using broadcasting:\n", normalized)  