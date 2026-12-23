
# 2D Kadane's Algorithm Explanation
# 
# The 2D Kadane's Algorithm is an extension of the 1D Kadane's algorithm used to find
# the maximum sum subarray in a 2D matrix (rectangular submatrix with maximum sum).
#
# BASIC CONCEPT:
# - In 1D Kadane's, we find the maximum sum contiguous subarray in a 1D array
# - In 2D Kadane's, we find the maximum sum rectangular submatrix in a 2D matrix
#
# HOW IT WORKS:
# 
# Step 1: Fix the left and right columns
# - We iterate through all possible pairs of left and right columns
# - For each pair, we treat the problem as a 1D problem
#
# Step 2: Compress rows between left and right columns
# - For the fixed left and right columns, we sum up all elements row-wise
# - This creates a 1D array where each element represents the sum of that row
#   between the left and right columns
#
# Step 3: Apply 1D Kadane's algorithm
# - On this compressed 1D array, we apply the standard Kadane's algorithm
# - This gives us the maximum sum subarray, which represents the best top and bottom rows
#
# Step 4: Track the maximum
# - We keep track of the maximum sum found and the coordinates (top, bottom, left, right)
#   of the rectangle that produces this sum
#
# TIME COMPLEXITY: O(n^2 * m) where n is number of columns and m is number of rows
# - We have O(n^2) pairs of left-right columns
# - For each pair, we do O(m) work for Kadane's algorithm
#
# SPACE COMPLEXITY: O(m) for storing the temporary row sums
#
# EXAMPLE:
# Matrix:
#   1   2  -1  -4
#  -8  -3   4   2
#   3   8  10   1
#
# The maximum sum rectangle would be:
#   2  -1
#  -3   4
#   8  10
# With sum = 20
#
# STEP-BY-STEP for this example:
# 1. Fix left=1, right=2 (columns with indices 1 and 2)
# 2. Compress rows: [2+(-1)=1, -3+4=1, 8+10=18]
# 3. Apply 1D Kadane on [1, 1, 18] → max sum = 20 (all three elements)
# 4. This gives us the rectangle from row 0 to row 2, columns 1 to 2

def kadane_1d(arr):
    # Standard 1D Kadane's algorithm
    # Returns maximum sum and the start and end indices
    max_sum = float('-inf')
    current_sum = 0
    start = 0
    end = 0
    temp_start = 0
    
    for i in range(len(arr)):
        current_sum += arr[i]
        
        if current_sum > max_sum:
            max_sum = current_sum
            start = temp_start
            end = i
        
        if current_sum < 0:
            current_sum = 0
            temp_start = i + 1
    
    return max_sum, start, end

def max_sum_rectangle(matrix):
    # 2D Kadane's Algorithm implementation
    if not matrix or not matrix[0]:
        return 0
    
    rows = len(matrix)
    cols = len(matrix[0])
    max_sum = float('-inf')
    final_left = 0
    final_right = 0
    final_top = 0
    final_bottom = 0
    
    # Fix the left column
    for left in range(cols):
        # Create a temporary array to store row sums
        temp = [0] * rows
        
        # Fix the right column
        for right in range(left, cols):
            # Add elements of current column to temp array
            for i in range(rows):
                temp[i] += matrix[i][right]
            
            # Apply 1D Kadane's algorithm on temp array
            current_sum, top, bottom = kadane_1d(temp)
            
            # Update maximum sum and coordinates if needed
            if current_sum > max_sum:
                max_sum = current_sum
                final_left = left
                final_right = right
                final_top = top
                final_bottom = bottom
    
    return max_sum, final_top, final_bottom, final_left, final_right