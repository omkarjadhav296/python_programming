# =========================================
# Kadane's Algorithm:
# 
# Kadane's Algorithm is used to find the maximum sum of a contiguous subarray within a one-dimensional array of numbers.
# 
# Simple Explanation:
# Imagine you have an array of numbers (both positive and negative).
# You want to find which consecutive numbers, when added together, give you the largest sum.
# 
# How it works:
# 1. Start from the beginning of the array
# 2. Keep adding numbers one by one to a running sum
# 3. If at any point the running sum becomes negative, reset it to 0
#    (because a negative sum will only decrease any future sum)
# 4. Keep track of the maximum sum seen so far
# 5. Continue until you reach the end of the array
# 
# Detailed Step-by-Step Process:
# - Initialize two variables:
#   * current_sum: keeps track of the sum of current subarray (starts at 0)
#   * max_sum: stores the maximum sum found so far (starts at negative infinity)
# 
# - For each element in the array:
#   * Add the element to current_sum
#   * If current_sum is greater than max_sum, update max_sum
#   * If current_sum becomes negative, reset it to 0
#     (we discard the current subarray and start fresh from next element)
# 
# Example:
# Array: [-2, 1, -3, 4, -1, 2, 1, -5, 4]
# 
# Step by step:
# Element: -2 → current_sum = -2, max_sum = -2, reset current_sum to 0
# Element: 1  → current_sum = 1, max_sum = 1
# Element: -3 → current_sum = -2, max_sum = 1, reset current_sum to 0
# Element: 4  → current_sum = 4, max_sum = 4
# Element: -1 → current_sum = 3, max_sum = 4
# Element: 2  → current_sum = 5, max_sum = 5
# Element: 1  → current_sum = 6, max_sum = 6
# Element: -5 → current_sum = 1, max_sum = 6
# Element: 4  → current_sum = 5, max_sum = 6
# 
# Result: Maximum subarray sum is 6 (subarray [4, -1, 2, 1])
# 
# Time Complexity: O(n) - we only traverse the array once
# Space Complexity: O(1) - we only use two variables regardless of input size
# 
# Why it's efficient:
# Instead of checking all possible subarrays (which would take O(n²) or O(n³) time),
# Kadane's algorithm makes a smart decision at each step to either continue the current
# subarray or start a new one, completing the task in just one pass through the array.
# =========================================


def max_subarray_sum(nums: list[int]) -> int:
    if not nums:
        raise ValueError("Input array must contain at least one element.")

    current_sum = nums[0]
    max_sum = nums[0]

    for num in nums[1:]:
        # Decide whether to start fresh at `num` or extend the previous subarray
        current_sum = max(num, current_sum + num)
        # Update the global maximum found so far
        max_sum = max(max_sum, current_sum)

    return max_sum

# Example usage
arr = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
num = [-1, 2, 3, -4]
print(max_subarray_sum(num))  # Output: 6







