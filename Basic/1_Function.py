# Import libraries here:
import math
from unittest import result

# ============================== 
# FUNCTION DECLARATION 
# ==============================

# def fun1 (x):
#     print(x)

# fun1(2)

def subTract (a,b):
  result = a - b
  return result

print(subTract(5, 3))

# ============================== 
# NESTED FUNCTIONS 
# ==============================
# Nested Functions in Python
# A nested function is a function defined inside another function
# The inner function has access to variables in the outer function's scope

# Purpose of nested function:
# 1. Encapsulation: Keep helper functions private within the scope of the main function
# 2. Access to outer scope: Inner functions can access variables from the enclosing function
# 3. Closures: Create functions that remember values from their enclosing scope
# 4. Code organization: Group related functionality together
# 5. Avoiding namespace pollution: Prevent helper functions from cluttering the global namespace
# 6. Factory functions: Create specialized functions based on parameters

def outer_function(x):
    # This is the outer/enclosing function
    # x is accessible to the inner function
    
    def inner_function(y):
        # This is the nested/inner function
        # It can access both x from outer scope and its own parameter y
        return x + y
        
    # Return the inner function
    return inner_function()

# Example 1: Basic nested function
def greeting(name):
    def hello():
        # Inner function accessing name from outer function
        return f"Hello {name}!"
    return hello()

# Example 2: Nested function with calculations
def calculator(operation):
    def add(x, y):
        return x + y
        
    def subtract(x, y): 
        return x - y
        
    def multiply(x, y):
        return x * y
        
    if operation == "add":
        return add
    elif operation == "subtract":
        return subtract
    else:
        return multiply
    
print(calculator('add')(5, 3))       # Outputs: 8
print(calculator('subtract')(5, 3))  # Outputs: 2
print(calculator('multiply')(5, 3))  # Outputs: 15

# Example 3: Nested function maintaining state
# Explain the nested function that maintains state using closures. 
# The outer function initializes a variable, and the inner function 
# modifies and returns that variable.
def counter():
    count = 0  # This variable is accessible to inner function
    
    def increment():
        nonlocal count  # Use nonlocal to modify outer variable
        count += 1
        return count
        
    return increment

def hypotenius (a,b):
    def Square(x):
        return x*x
    return math.sqrt(Square(a)+Square(b))

print('The value of hypotenius is ', hypotenius(3,4))


# ===================================== 
# CLOSURE:
# 
# A closure is when an inner function "remembers" and can access 
# variables from its outer function, even after the outer function 
# has finished executing.
# 
# Think of it like a backpack: The inner function carries a backpack 
# containing variables from the outer function.
# Even when the outer function is done, the inner function still has 
# access to those variables in its backpack.
#
# Key points:
# 1. You have a function inside another function (nested function)
# 2. The inner function uses variables from the outer function
# 3. The outer function returns the inner function
# 4. The inner function "remembers" the outer function's variables even after outer function completes
#
# Real-world analogy: 
# Imagine a factory (outer function) that creates customized machines (inner functions).
# Each machine remembers the settings (variables) it was created with, even after leaving 
# the factory. 

# The 'nonlocal' keyword is used to modify variables from an enclosing (outer) function's scope
# It is essential in production-grade code for the following reasons:

# 1. STATE MANAGEMENT: Allows inner functions to maintain and modify state across multiple calls
# 2. ENCAPSULATION: Keeps state private within a function scope, preventing global namespace pollution
# 3. CLOSURE IMPLEMENTATION: Enables proper closure behavior where inner functions need to modify outer variables
# 4. THREAD SAFETY: When combined with proper locking mechanisms, helps create thread-safe counters and accumulators
# 5. FACTORY PATTERNS: Essential for creating configurable function factories that maintain internal state

# Without 'nonlocal', attempting to modify an outer variable creates a new local variable instead
# This leads to UnboundLocalError or unexpected behavior in production code

# Example demonstrating the necessity of 'nonlocal' in production scenarios:
def create_rate_limiter(max_calls, time_window):
    """Production-grade rate limiter using nonlocal for state management"""
    call_count = 0
    last_reset = 0
    
    def check_and_increment():
        nonlocal call_count, last_reset  # Without this, we cannot modify outer scope variables
        import time
        current_time = time.time()
        
        # Reset counter if time window has passed
        if current_time - last_reset > time_window:
            call_count = 0
            last_reset = current_time
        
        # Check if rate limit exceeded
        if call_count >= max_calls:
            return False
        
        call_count += 1  # This modification requires 'nonlocal'
        return True
    
    return check_and_increment

# Production use case: API rate limiting
api_limiter = create_rate_limiter(max_calls=100, time_window=60)

# Example: Database connection pool manager
def create_connection_pool(max_connections):
    """Manages database connections using nonlocal for active connection tracking"""
    active_connections = 0
    
    def acquire_connection():
        nonlocal active_connections  # Required to track connection count
        if active_connections < max_connections:
            active_connections += 1
            return True
        return False
    
    def release_connection():
        nonlocal active_connections  # Required to decrement connection count
        if active_connections > 0:
            active_connections -= 1
    
    return acquire_connection, release_connection

# Example: Retry mechanism with exponential backoff
def create_retry_handler(max_retries):
    """Production-grade retry handler using nonlocal for attempt tracking"""
    retry_count = 0
    
    def attempt_operation(operation):
        nonlocal retry_count  # Tracks retry attempts across function calls
        while retry_count < max_retries:
            try:
                result = operation()
                retry_count = 0  # Reset on success
                return result
            except Exception as e:
                retry_count += 1  # Increment requires nonlocal
                if retry_count >= max_retries:
                    raise Exception(f"Failed after {max_retries} attempts") from e
    
    return attempt_operation # =====================================


# Example 1: Basic closure that remembers the outer function's variable
def make_multiplier(x):
    # Outer function takes a parameter x
    def multiply(n):
        # Inner function has access to x from outer scope
        return x * n
    return multiply

# Creating closures with different multipliers
times_two = make_multiplier(2)
times_three = make_multiplier(3)
print(times_two.__closure__)

# Using the closures
print(times_two(5))    # Outputs: 10 
print(times_three(5))  # Outputs: 15

# Example 2: Closure maintaining state
def counter():
    count = 0
    def increment():
        nonlocal count  # Using nonlocal to modify outer scope variable
        count += 1
        return count
    return increment

# Create counter closure
counter1 = counter()
print(counter1())  # Outputs: 1
print(counter1())  # Outputs: 2

# Example 3: Closure with multiple variables
def greeting(msg):
    name = "User"
    def display(x):
        # Has access to both msg and name
        return f"{msg} {name}, {x}"
    return display

# Create greeting closure
hello = greeting("Hello")
print(hello("Good morning!"))  # Outputs: Hello User, Good morning!

# # Example: 1 
# def outer_function(x):
#     def inner_function(y):
#         return x + y
#     return inner_function

# # Create closure
# closure = outer_function(10)
# # Call closure
# result = closure(5)
# print(result)  # Prints 15


# # Example: 2
# def init():
#     name="Omkar"
#     def displayName():
#         print(name)
#     displayName()

# init()

# '''============================== FLOW-OF-EXECUTION ============================='''

# # Flow of execution explanation
# def function_a():
#     # 1. When function_a is called, execution starts here
#     print("Starting function A")
#     # 2. This line executes next
#     function_b() 
#     # 4. After function_b completes, execution continues here
#     print("Back in function A")

# def function_b():
#     # 3. When function_b is called from function_a, execution jumps here
#     print("Inside function B")

# # 5. Program starts executing from here
# function_a()


# def print_Layers():
#     print ("I'm a lumberjack, and I'm Ok")
#     print ("I sleep all night and I work all day")


# def repeat_Layers():
#     print_Layers()
#     print_Layers()


# # Code execution starts here:
# repeat_Layers()

'''--------------------------------COMPOSITION------------------------'''
''' 
One of the most useful features of programming language is their ability to take small building blocks and compose them. e.g., argument of a function can be any kind of expression, including arithmeic operators.
'''

# degrees= 120;

# # here expression is used as an parameters inside the inbuilt function
# x = math.sin(degrees/360 * 2 * math.pi) 

# print(x)


################################################################################
'''------------------------------------Exercise------------------------------'''
################################################################################

# Problem:1
'''
 Write a function named right_justify that takes a string named 's' as a parameter and prints the string with enough leading spaces so that the last letter of the string is in column 70 of the display.

 Solution:
 There are 70 columns in the display as per the problem statement and we need to reserve the columns in that display so that our sentence is rightly justified. 

 for that we calculated the length of the string. and minimize that lenght from the 70, (70-l(s)). this much space we need left to rightly_justify our string. 
 '''

# def right_justify(s):
#     print("_"*(70-len(s))+s)  # (70-5 = 65* _)

# right_justify("I'm Omkar Jadhav")

'''--------------------------------------------------------------------------'''

# Problem:2
'''
A function object is a value you can assign to a variable or pass as an argument. For example, do_twice is a function that takes a function object as an argument and calls it twice:

def do_twice(f):
    f()
    f()

Here's an example that uses do_twice to call a function named print_spam twice.

def print_spam():
    print('spam')

do_twice(print_spam)

Type this example into a script and test it.

Modify do_twice so that it takes two arguments, a function object and a value, and calls the function twice, passing the value as an argument.

Write a more general version of print_spam, called print_twice, that takes a string as a parameter and prints it twice.

Use the modified version of do_twice to call print_twice twice, passing 'spam' as an argument.

Define a new function called do_four that takes a function object and a value and calls the function four times, passing the value as a parameter. There should be only two statements in the body of this function, not four.

Solution:
'''

# # def do_twice(f, x):
# #     f(x)
# #     f(x)

# # do_twice(print, 'Omkar')

# def check_number(num):
#     if num > 0:
#         return "Number is positive"
#     elif num < 0:
#         return "Number is negative" 
#     else:
#         return "Number is zero"

# def check_grade(score):
#     if score >= 90:
#         return 'A'
#     elif score >= 80:
#         return 'B'
#     elif score >= 70:
#         return 'C'
#     elif score >= 60:
#         return 'D'
#     else:
#         return 'F'

# def check_even_odd(num):
#     if num % 2 == 0:
#         return "Even"
#     else:
#         return "Odd"

# def check_age_group(age):
#     if age < 13:
#         return "Child"
#     elif age < 20:
#         return "Teenager"
#     elif age < 65:
#         return "Adult"
#     else:
#         return "Senior"



# string= "I'm Omkar Jadhav"

# def reverse_string(st):
#     split = st.split()[::-1]
#     join_words= ' '.join(split)
    

#     return split

# print(reverse_string(string))