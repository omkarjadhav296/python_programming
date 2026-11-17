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


# sorting the DataFrame by a specific column
sorted_Index= index.sort_index(axis=1, ascending= True)
print(f"Sorted_values by Index \n{sorted_Index}")

