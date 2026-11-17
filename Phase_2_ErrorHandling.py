
# ERROR AND EXCEPTION HANDLING IN PYTHON - DETAILED EXPLANATION

# 1. BASIC TRY-EXCEPT BLOCK
# The most fundamental way to handle exceptions in Python
# Syntax: try block contains code that might raise an exception
#         except block handles the exception if it occurs

# try:
#     result= 10/0
# except ZeroDivisionError:
#     print(f"cannot divide by zero")

# 2. CATCHING MULTIPLE EXCEPTIONS
# You can handle different exception types separately

# try:
#     number = int("abc")  # ValueError
#     result = 10 / 0      # ZeroDivisionError
# except ValueError:
#     print("Invalid conversion to integer")
# except ZeroDivisionError:
#     print("Cannot divide by zero")

     
# 3. CATCHING MULTIPLE EXCEPTIONS IN ONE BLOCK
# Use a tuple to catch multiple exception types with the same handler

# try:
#     result= 10 + "5"    
# except (ValueError, TypeError, KeyError) as e:
#     print(f"An error occurred: {e}")

# 4. CATCHING ALL EXCEPTIONS
# Use a bare except or Exception to catch any exception
# Note: This is generally not recommended as it can hide bugs

# try:
#     # Some code
#     pass
# except Exception as e:
#     print(f"An unexpected error occurred: {e}")

# 5. THE ELSE CLAUSE
# Code in the else block runs only if NO exception was raised in try block

# try:
#     result = 10 / 2
# except ZeroDivisionError:
#     print("Division by zero!")
# else:
#     print(f"Division successful: {result}")

# 6. THE FINALLY CLAUSE
# Code in finally block ALWAYS executes, whether exception occurred or not
# Useful for cleanup operations (closing files, releasing resources)

# try:
#     file = open("data.txt", "r")
#     content = file.read()
# except FileNotFoundError:
#     print("File not found")
# finally:
#     # This will always execute
#     if 'file' in locals():
#         file.close()

# 7. RAISING EXCEPTIONS
# You can manually raise exceptions using the 'raise' keyword

# def validate_age(age):
#     if age < 0:
#         raise ValueError("Age cannot be negative")
#     if age > 150:
#         raise ValueError("Age seems unrealistic")
#     return True

# # 8. CREATING CUSTOM EXCEPTIONS
# # Define your own exception classes by inheriting from Exception

# class InsufficientFundsError(Exception):
#     """Custom exception for banking operations"""
#     def __init__(self, balance, amount):
#         self.balance = balance
#         self.amount = amount
#         self.message = f"Insufficient funds: balance={balance}, required={amount}"
#         super().__init__(self.message)

# def withdraw(balance, amount):
#     if amount > balance:
#         raise InsufficientFundsError(balance, amount)
#     return balance - amount

# 9. RE-RAISING EXCEPTIONS
# You can catch an exception, do some processing, and re-raise it

# try:
#     result = 10 / 0
# except ZeroDivisionError as e:
#     print("Logging the error...")
    # raise  # Re-raises the same exception

# 10. EXCEPTION CHAINING
# Link exceptions to show the original cause using 'from'

# try:
#     result = int("abc")
# except ValueError as e:
#     raise RuntimeError("Failed to process data") from e

# 11. NESTED TRY-EXCEPT BLOCKS
# You can nest try-except blocks for granular error handling

# try:
#     try:
#         result = 10 / 0
#     except ZeroDivisionError:
#         print("Inner exception handled")
#         raise  # Re-raise to outer block
# except ZeroDivisionError:
#     print("Outer exception handled")

# # 12. USING ASSERTIONS
# # Assertions are used for debugging; they raise AssertionError if condition is False

# def calculate_average(numbers):
#     assert len(numbers) > 0, "List cannot be empty"
#     return sum(numbers) / len(numbers)

# 13. CONTEXT MANAGERS (with statement)
# Automatically handle setup and cleanup, even if exceptions occur

# with open("data.txt", "w") as file:
#     file.write("Hello")
#     # File automatically closes even if exception occurs

# # 14. COMPLETE EXAMPLE WITH ALL COMPONENTS

# def process_data(filename):
#     """Complete example demonstrating exception handling"""
#     try:
#         # Try to open and process file
#         with open(filename, 'r') as file:
#             data = file.read()
#             result = int(data)
#             return result / 10
    
#     except FileNotFoundError:
#         print(f"Error: File '{filename}' not found")
#         return None
    
#     except ValueError:
#         print("Error: File contains invalid data")
#         return None
    
#     except ZeroDivisionError:
#         print("Error: Division by zero")
#         return None
    
#     except Exception as e:
#         print(f"Unexpected error: {type(e).__name__}: {e}")
#         return None
    
#     else:
#         print("File processed successfully")
    
#     finally:
#         print("Cleanup completed")

# 15. BEST PRACTICES
# - Be specific: Catch specific exceptions rather than using bare except
# - Don't silence exceptions: Always log or handle them appropriately
# - Use finally for cleanup: Ensure resources are released
# - Create custom exceptions: For domain-specific errors
# - Document exceptions: Use docstrings to document what exceptions a function raises
# - Fail fast: Raise exceptions early when invalid state is detected
# - Don't use exceptions for flow control: Use them for exceptional cases only


# def divide (x,y):
#     try:
#         result = x/y
#     except ZeroDivisionError:
#         raise ZeroDivisionError ("Cannot Divide by Zero")
#     except TypeError:
#         raise TypeError ("Kindly Provide Numerator or dnominator")

# divide(2, "1")


# Building a Custom Exception Class
class CustomError(Exception):
    """Custom exception class for demonstration"""
    def __init__(self, message):
        self.message = message
        super().__init__(self.message)
        
def risky_operation(value):
    if value < 0:
        raise CustomError("Negative values not allowed")
    elif value == 0:
        raise CustomError("Zero value not allowed")
    return value * 2

try:
    print(risky_operation(-5))
except CustomError as e:
    print(f"Caught custom exception: {e}")