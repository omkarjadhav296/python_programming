# ============================
# A set is an unordered collection of unique elements in Python
# Sets are defined using curly braces {} or the set() constructor

# Key properties of sets:
# 1. Unordered: Elements have no specific order or index
# 2. Unique elements: Duplicate values are automatically removed
# 3. Mutable: You can add or remove elements after creation
# 4. Elements must be immutable: Can contain numbers, strings, tuples, but not lists or dictionaries
# 5. No indexing or slicing: Cannot access elements by position

# Example of creating a set
my_set = {1, 2, 3, 4, 5}

# Duplicates are automatically removed
set_with_duplicates = {1, 2, 2, 3, 3, 3}  # Results in {1, 2, 3}

# Common set operations:
# - add(): Add a single element
# - remove(): Remove an element (raises error if not found)
# - discard(): Remove an element (no error if not found)
# - union(): Combine two sets
# - intersection(): Find common elements
# - difference(): Find elements in one set but not another
# - symmetric_difference(): Find elements in either set but not both 
# ============================

