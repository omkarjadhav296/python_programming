# ========================================================
# CLASS:
# ========================================================
'''
 A class is a blueprint for creating objects. It defines a set of 
 attributes and methods that the created objects will have. Classes allow us to 
 model real-world entities and their behaviors in code. An object is an instance of a class.

 By convention, class names in Python are written in CamelCase (e.g., MyClass, Robot, etc.).
'''
# ========================================================

# Blueprints and building objects
class Robot:
    pass # This is a placeholder for an empty class. It doesn't do anything yet.

# # Once blueprint is drawn, we can create physical object from it
my_robot= Robot()  # Create an instance of Robot

# print(my_robot)

# Adding life to our robot
'''
We will add Attributes, which are characteristics like name, color, and the functionality of the robot. 
We will also add Methods, which are actions that the robot can perform, such as moving, speaking, 
or performing tasks.

we will use the __init__ method to initialize the attributes of our robot when we create an instance of it.
'''

class Robot:

    """
    Hi I am a Robot class. I can be used to create robot objects with specific 
    attributes and behaviors.
    """
    def __init__(self, name, color, battery=100):
        self.name = name  # 'self' refers to the instance being created
        self.color = color
        self.__battery = battery  # Private attribute to store battery level
    
    # adding methods to our robot
    def speak(self, message):
        print(f"{self.name} says: {message}")

    def move(self, direction):
        return f"{self.name} moves {direction}"
    
    def get_battery(self):
        return self.__battery  # Accessing the private attribute __battery
    
    def set_battery(self, level):
        self.__battery = level  # Setting the private attribute __battery
    
print(Robot.__doc__) # output: Hi I am a Robot class. I can be used.....

# Creating an instance of Robot with attributes
my_robot = Robot("Robo", "red")

# Accessing attributes
print(my_robot.name)  # Output: Robo

# Calling methods
print(my_robot.speak("Hello, I am a robot!"))  # Output: Robo says: Hello, I am a robot!
print(my_robot.move("forward"))  # Output: Robo moves forward



# ========================================================
# A Family Tree:
# ========================================================
'''
 Imagine factory of robots became successful and they started making more spcialized robots e.g. DRONES.
 A Drone is a Robot. It still needs a name, a color, and the basic ability to move and speak. However, 
 if we write a brand new Drone class from scratch, we will be repeating a lot of code.

 Instead, we can create a new class that inherits everything from our existing Robot blueprint, 
 and then just add the new, special features.

 syntax: class ChildClass(ParentClass):
 class Drone(Robot):
     def fly(self, altitude):
         return f"{self.name} flies at {altitude} meters"
'''
# ========================================================

class Drone(Robot):
    
    def fly (self, altitude):
        return f"{self.name} flies at {altitude} meters"
    
    # Polymorphism: We can also override the move method to make it more suitable for a drone.
    def move(self, direction):
        return f"{self.name} moves {direction} in the air"
    
my_drone = Drone("Sky", "Blue")  # Create an instance of Drone with name and color

print(my_drone.name)
print(my_drone.color)
print(my_drone.fly(100))  # Output: Sky flies at 100 meters
print(my_drone.move("forward"))  # Output: Sky moves forward


# ========================================================
# ENCAPSULATION:
# ========================================================

'''
# Encapsulation is the practice of bundling data (attributes) and methods that operate on that data within a single unit (class),
# while restricting direct access to some of the object's components. This is achieved through access modifiers (public, protected, private)
# and getter/setter methods, protecting the internal state of an object from unintended external interference.
 
Encapsulation is like the casing around a smartphone battery 🔋. 
You can check the battery percentage on the screen, but the manufacturer 
hides the actual physical battery so you can't accidentally cross the wires and break the phone.

to access the battery level, we use getter and setter methods, which allow us to 
interact with the battery attribute without directly exposing it.
'''
# ========================================================

# print(my_robot.__battery)  # This will raise an AttributeError because __battery is private
print(f"Battery level of my robot is {my_robot.get_battery()}")  # This will print the battery level (100)
print(my_robot.set_battery(80))  # This will set the battery level to 80
print(my_robot.get_battery())  # This will print the battery level (80)

# ========================================================
# COMPREHENSIVE ENCAPSULATION EXAMPLES
# ========================================================
"""
This section demonstrates all forms of encapsulation in Python:
1. Public attributes (no underscore)
2. Protected attributes (single underscore _)
3. Private attributes (double underscore __)
4. Property decorators (@property, @setter, @deleter)
5. Name mangling
6. Getter and setter methods
"""

# ========================================================
# Example 1: Basic Encapsulation with Access Modifiers
# ========================================================

class BankAccount:
    """Demonstrates public, protected, and private attributes."""
    
    def __init__(self, account_holder, balance, pin):
        # Public attribute - can be accessed directly
        self.account_holder = account_holder
        
        # Protected attribute - intended for internal use (convention)
        self._account_type = "Savings"
        
        # Private attribute - name mangled to prevent direct access
        self.__balance = balance
        self.__pin = pin
    
    # Getter method for private balance
    def get_balance(self):
        """Returns the current balance."""
        return self.__balance
    
    # Setter method for private balance with validation
    def set_balance(self, amount):
        """Sets balance with validation."""
        if amount >= 0:
            self.__balance = amount
        else:
            raise ValueError("Balance cannot be negative")
    
    # Method to verify PIN (encapsulation of sensitive data)
    def verify_pin(self, pin):
        """Verifies if the provided PIN matches."""
        return self.__pin == pin
    
    # Method that uses private attributes internally
    def withdraw(self, amount, pin):
        """Withdraw money with PIN verification."""
        if not self.verify_pin(pin):
            return "Invalid PIN"
        if amount > self.__balance:
            return "Insufficient funds"
        self.__balance -= amount
        return f"Withdrawn ${amount}. New balance: ${self.__balance}"


# Demonstration
account = BankAccount("John Doe", 1000, "1234")
print(account.account_holder)  # Public - accessible
print(account._account_type)   # Protected - accessible but discouraged
# print(account.__balance)     # Private - will raise AttributeError
print(account.get_balance())   # Correct way to access private attribute
print(account.withdraw(100, "1234"))


# ========================================================
# Example 2: Property Decorators (Pythonic Encapsulation)
# ========================================================

class Employee:
    """Demonstrates @property decorator for encapsulation."""
    
    def __init__(self, name, salary):
        self._name = name
        self.__salary = salary  # Private attribute
    
    # Property getter - allows reading like an attribute
    @property
    def salary(self):
        """Get the salary."""
        return self.__salary
    
    # Property setter - allows setting with validation
    @salary.setter
    def salary(self, value):
        """Set salary with validation."""
        if value < 0:
            raise ValueError("Salary cannot be negative")
        if value > 1000000:
            raise ValueError("Salary exceeds maximum limit")
        self.__salary = value
    
    # Property deleter - controls deletion
    @salary.deleter
    def salary(self):
        """Delete salary (set to 0)."""
        print("Deleting salary...")
        self.__salary = 0
    
    # Read-only property (no setter)
    @property
    def name(self):
        """Get employee name (read-only)."""
        return self._name
    
    # Computed property
    @property
    def annual_salary(self):
        """Calculate annual salary."""
        return self.__salary * 12


# Demonstration
emp = Employee("Alice", 5000)
print(emp.salary)           # Uses @property getter
emp.salary = 6000           # Uses @property setter
print(emp.annual_salary)    # Uses computed property
# emp.name = "Bob"          # Will raise AttributeError (read-only)
del emp.salary              # Uses @property deleter


# ========================================================
# Example 3: Complete Encapsulation with Validation
# ========================================================

class Student:
    """Demonstrates complete encapsulation with validation."""
    
    def __init__(self, name, age, grade):
        self.__name = name
        self.__age = age
        self.__grade = grade
        self.__courses = []  # Private list
    
    # Name property with validation
    @property
    def name(self):
        return self.__name
    
    @name.setter
    def name(self, value):
        if not isinstance(value, str) or len(value) < 2:
            raise ValueError("Name must be a string with at least 2 characters")
        self.__name = value
    
    # Age property with validation
    @property
    def age(self):
        return self.__age
    
    @age.setter
    def age(self, value):
        if not isinstance(value, int) or value < 5 or value > 100:
            raise ValueError("Age must be between 5 and 100")
        self.__age = value
    
    # Grade property with validation
    @property
    def grade(self):
        return self.__grade
    
    @grade.setter
    def grade(self, value):
        if value not in ['A', 'B', 'C', 'D', 'F']:
            raise ValueError("Grade must be A, B, C, D, or F")
        self.__grade = value
    
    # Encapsulated method to manage courses
    def add_course(self, course):
        """Add a course to the student's list."""
        if course not in self.__courses:
            self.__courses.append(course)
    
    def get_courses(self):
        """Return a copy of courses (prevents external modification)."""
        return self.__courses.copy()
    
    def __str__(self):
        return f"Student: {self.__name}, Age: {self.__age}, Grade: {self.__grade}"


# Demonstration
student = Student("Bob", 20, "A")
print(student.name)
student.age = 21
student.add_course("Math")
student.add_course("Physics")
print(student.get_courses())


# ========================================================
# Example 4: Name Mangling Demonstration
# ========================================================

class SecureData:
    """Demonstrates Python's name mangling for private attributes."""
    
    def __init__(self, public_data, private_data):
        self.public_data = public_data      # Public
        self._protected_data = "Protected"  # Protected (convention)
        self.__private_data = private_data  # Private (name mangled)
    
    def access_private(self):
        """Internal method can access private data."""
        return self.__private_data
    
    def show_mangled_name(self):
        """Show how name mangling works."""
        return f"Private data accessed internally: {self.__private_data}"


# Demonstration
secure = SecureData("Public Info", "Secret Info")
print(secure.public_data)           # Direct access
print(secure._protected_data)       # Accessible but discouraged
# print(secure.__private_data)      # AttributeError
print(secure.access_private())      # Correct way
# Name mangling: Python internally renames __private_data to _SecureData__private_data
print(secure._SecureData__private_data)  # Possible but strongly discouraged


# ========================================================
# Example 5: Encapsulation with Class Methods
# ========================================================

class Counter:
    """Demonstrates encapsulation with class-level data."""
    
    __instance_count = 0  # Private class variable
    
    def __init__(self, name):
        self.__name = name
        Counter.__instance_count += 1
    
    @classmethod
    def get_instance_count(cls):
        """Public interface to access private class variable."""
        return cls.__instance_count
    
    @classmethod
    def reset_count(cls):
        """Reset the instance counter."""
        cls.__instance_count = 0
    
    @property
    def name(self):
        return self.__name


# Demonstration
c1 = Counter("First")
c2 = Counter("Second")
print(Counter.get_instance_count())  # Output: 2


# ========================================================
# Example 6: Encapsulation in Inheritance
# ========================================================

class Vehicle:
    """Parent class with encapsulated attributes."""
    
    def __init__(self, brand, model):
        self._brand = brand          # Protected
        self.__model = model         # Private
        self.__mileage = 0          # Private
    
    @property
    def model(self):
        """Getter for private model."""
        return self.__model
    
    def add_mileage(self, miles):
        """Encapsulated method to update mileage."""
        if miles > 0:
            self.__mileage += miles
    
    def get_mileage(self):
        """Getter for private mileage."""
        return self.__mileage


class Car(Vehicle):
    """Child class demonstrating encapsulation in inheritance."""
    
    def __init__(self, brand, model, num_doors):
        super().__init__(brand, model) 
        self.__num_doors = num_doors  # Private to Car class
    
    def get_info(self):
        """Can access protected but not private parent attributes."""
        return f"{self._brand} {self.model} with {self.__num_doors} doors"


# Demonstration
car = Car("Toyota", "Camry", 4)
print(car.get_info())
car.add_mileage(100)
print(car.get_mileage())
# print(car.__num_doors)  # AttributeError - private to Car

# ========================================================
# POLYMORPHISM:
# ========================================================
'''
Polymorphism allows objects of different types to be treated as instances of the same type through a 
common interface. In our example, both Robot and Drone classes have a move method, but they behave differently.
This is polymorphism in action.
'''
# ========================================================

print(my_robot.move("forward"))  # Output: Robo moves forward
print(my_drone.move("forward"))  # Output: Sky moves forward in the air


# Adding methods to existing classes without modifying the original class 
# definition is also possible in Python.
def speed (self, speed):
    return f"{self.name} moves at {speed} km/h"

Robot.speed = speed # This adds the speed method to the Robot class, and since Drone inherits from Robot, it also gets this method.


print(my_robot.speed(10))  # Output: Robo moves at 10 km/h
print(my_drone.speed(50))  # Output: Sky moves at 50 km/h




# ==========================================================
# DECORATORS:
# ==========================================================

import functools
import time
from abc import ABC, abstractmethod


'''
 A decorator is a design pattern in Python that allows you to modify or extend 
 the behavior of functions or classes without permanently modifying their code.
 Think of it as "wrapping" a function with additional functionality.

 Basic concept: A decorator is a function that takes another function as input
 and returns a modified version of that function.

 *Decorators are commonly used for:
    1) Logging- Logging function calls
    2) Timing- Timing function execution
    3) Authentication/Authorization- Checking user permissions before executing a function
    4) Caching - Caching results
    5) Validation - Input validation

# ========================================================
# DECORATOR SYNTAX REFERENCE
# ========================================================
"""
This section provides a comprehensive reference for decorator syntax in Python,
covering all common patterns and use cases.
"""

# ========================================================
# 1. BASIC DECORATOR SYNTAX
# ========================================================

# Simple decorator without arguments
def simple_decorator(func):
    """Basic decorator that wraps a function."""
    def wrapper(*args, **kwargs):
        # Code before function execution
        result = func(*args, **kwargs)
        # Code after function execution
        return result
    return wrapper

# Usage:
@simple_decorator
def my_function():
    pass

# Equivalent to:
# my_function = simple_decorator(my_function)


# ========================================================
# 2. DECORATOR WITH FUNCTOOLS.WRAPS
# ========================================================

def proper_decorator(func):
    """Decorator that preserves function metadata."""
    @functools.wraps(func)  # Preserves original function's name, docstring, etc.
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        return result
    return wrapper


# ========================================================
# 3. DECORATOR WITH ARGUMENTS (THREE-LEVEL NESTING)
# ========================================================

def decorator_with_args(arg1, arg2):
    """Decorator factory that accepts arguments."""
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            # Can use arg1, arg2 here
            result = func(*args, **kwargs)
            return result
        return wrapper
    return decorator

# Usage:
@decorator_with_args("value1", "value2")
def my_function():
    pass

# Equivalent to:
# my_function = decorator_with_args("value1", "value2")(my_function)


# ========================================================
# 4. CLASS AS DECORATOR (WITHOUT ARGUMENTS)
# ========================================================

class ClassDecorator:
    """Class-based decorator without arguments."""
    
    def __init__(self, func):
        functools.update_wrapper(self, func)
        self.func = func
    
    def __call__(self, *args, **kwargs):
        # Code before function execution
        result = self.func(*args, **kwargs)
        # Code after function execution
        return result

# Usage:
@ClassDecorator
def my_function():
    pass


# ========================================================
# 5. CLASS AS DECORATOR (WITH ARGUMENTS)
# ========================================================

class ClassDecoratorWithArgs:
    """Class-based decorator with arguments."""
    
    def __init__(self, arg1, arg2):
        # Store decorator arguments
        self.arg1 = arg1
        self.arg2 = arg2
    
    def __call__(self, func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            # Can use self.arg1, self.arg2 here
            result = func(*args, **kwargs)
            return result
        return wrapper

# Usage:
@ClassDecoratorWithArgs("value1", "value2")
def my_function():
    pass


# ========================================================
# 6. STACKING MULTIPLE DECORATORS
# ========================================================

@decorator1
@decorator2
@decorator3
def my_function():
    pass

# Equivalent to:
# my_function = decorator1(decorator2(decorator3(my_function)))
# Decorators are applied from bottom to top


# ========================================================
# 7. DECORATOR FOR CLASS METHODS
# ========================================================

class MyClass:
    @simple_decorator
    def instance_method(self):
        pass
    
    @classmethod
    @simple_decorator
    def class_method(cls):
        pass
    
    @staticmethod
    @simple_decorator
    def static_method():
        pass


# ========================================================
# 8. CLASS DECORATOR (DECORATING ENTIRE CLASS)
# ========================================================

def class_decorator(cls):
    """Decorator that modifies a class."""
    # Modify class attributes or methods
    cls.new_attribute = "value"
    return cls

# Usage:
@class_decorator
class MyClass:
    pass


# ========================================================
# 9. PROPERTY DECORATOR SYNTAX
The @property decorator in Python converts a method into a "read-only" attribute.
It allows you to access a method like an attribute (without parentheses) while
still maintaining control over how the value is computed or retrieved.

Key benefits:
1. Provides controlled access to private attributes
2. Allows computed attributes (calculated on-the-fly)
3. Enables validation when setting values (with @property.setter)
4. Makes code more readable and Pythonic

Basic syntax:
- @property: Creates a getter (read access)
- @attribute.setter: Creates a setter (write access with validation)
- @attribute.deleter: Creates a deleter (controls deletion)
# ========================================================

class MyClass:
    def __init__(self):
        self._value = None
    
    @property
    def value(self):
        """Getter method."""
        return self._value
    
    @value.setter
    def value(self, new_value):
        """Setter method."""
        self._value = new_value
    
    @value.deleter
    def value(self):
        """Deleter method."""
        del self._value


# ========================================================
# 10. BUILT-IN DECORATORS
# ========================================================

class MyClass:
    # @staticmethod - Method doesn't need self or cls
    @staticmethod
    def static_method():
        pass
    
    # @classmethod - Method receives class as first argument
    @classmethod
    def class_method(cls):
        pass
    
    # @property - Converts method to read-only attribute
    @property
    def my_property(self):
        return self._value
    
    # @abstractmethod - Requires implementation in subclass
    @abstractmethod
    def abstract_method(self):
        pass


# ========================================================
# 11. DECORATOR SYNTAX PATTERNS SUMMARY
# ========================================================

# Pattern 1: Simple function decorator
@decorator
def func():
    pass

# Pattern 2: Decorator with arguments
@decorator(arg1, arg2)
def func():
    pass

# Pattern 3: Multiple decorators
@decorator1
@decorator2
def func():
    pass

# Pattern 4: Class as decorator
@ClassDecorator
def func():
    pass

# Pattern 5: Class decorator with arguments
@ClassDecorator(arg1, arg2)
def func():
    pass

# Pattern 6: Decorating a class
@decorator
class MyClass:
    pass

# Pattern 7: Built-in decorators
class MyClass:
    @staticmethod
    def method():
        pass
    
    @classmethod
    def method(cls):
        pass
    
    @property
    def method(self):
        pass    '''
# ==========================================================
# Example-1: How to create a simple decorator
# ==========================================================

def my_decorator(func):
    def wrapper():
        print("Something is happening before the function is called.")
        func()
        print("Something is happening after the function is called.")
    return wrapper


@my_decorator
def say_hello():
    '''
        When you call say_hello(), it actually calls the wrapper function
        which adds extra behavior before and after the original function.
    '''
    print("Hello!")

say_hello()

# ==========================================================
# Example-2: A more practical example with arguments and return value
'''
 Decorators can also accept arguments and preserve function metadata:
'''
# ==========================================================

def log_calls(func):
    
    @functools.wraps(func) # This preserves the original function's metadata (like name and docstring)
    def wrapper(*args, **kwargs):
        print(f"Calling function {func.__name__} with arguments {args} and keyword arguments {kwargs}")
        return func(*args, **kwargs)
    return wrapper

@log_calls
def add(a, b):
    return a + b

result = add(3, 5)
print(result)


# =========================================================
# Example-3: Decorator with arguments
# =========================================================


# LEVEL 1: The Outer Function
# This takes the argument 'n' for how many times to repeat
# It returns the actual decorator function
def repeat(n):
    '''Decorator that repeats a function call 'n' times.'''
    
    # ==========================================
    # LEVEL 2: The Actual Decorator
    # This takes the function that is being decorated (func)
    # ==========================================
    def decorator(func):

        # functools.wraps preserves the original function's name and docstring
        @functools.wraps(func)

        # ==========================================
        # LEVEL 3: The Wrapper
        # This takes the arguments passed to the original function (*args, **kwargs)
        # ==========================================
        def wrapper(*args, **kwargs):
            for i in range(n):
                print(f"Excetion {i+1} of {n}")
                result = func(*args, **kwargs)
            return result
        return wrapper 
    return decorator

@repeat(4)
def greet(name):
    print(f"Hello, {name}!")

greet("Alice")


# ========================================================
# Example-4: Timing a function execution with a decorator
# ========================================================

def timer(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        print(f"time taken to execute by {func.__name__}: {end_time - start_time:.4f} seconds")
        return result
    return wrapper


@timer
def compute_squares(n):
    return [i**2 for i in range(n)]

print(f"Sqaures are: {compute_squares(3)}")



# ========================================================
# Class Methods and Static Methods:
# ========================================================
'''
Class methods are methods that are bound to the class and not to an instance of the class.
They can be called on the class itself, rather than on an instance of the class.
Static methods are methods that are not bound to either the class or an instance of the class.
They are just regular functions that happen to be defined inside a class.

1. Class methods are defined using the @classmethod decorator and take 'cls' as the first parameter, 
   which refers to the class itself. They can access and modify class state that applies across all 
   instances of the class. They are often used for alternative constructors or methods that
   need to work with the class itself rather than an instance.

* Working of class method:
   - When you call a class method, Python automatically passes the class (cls) as the first argument 
     to the method. This allows the method to access class-level attributes and other class methods.

2. Static methods are defined using the @staticmethod decorator and don't take any special first parameter.
    They can't access or modify class state or instance state. They are often used as utility functions 
    that perform a task in isolation, without needing to interact with the class or its instances.

    * Working of static method:
   - When you call a static method, it behaves like a regular function. It doesn't receive any 
     automatic arguments (like 'self' or 'cls') and can't access class or instance
     
    * class state: Class state refers to data that is shared among all instances of a class. This is 
      typically stored in class variables, which are defined within the class but outside any methods.
    
    * instance state: Instance state refers to data that is unique to each instance of a class. This is 
      typically stored in instance variables, which are defined within the __init__ method or other 
      methods and prefixed with 'self.' when accessed from an instance.
'''
# ========================================================

# Class method example
class Robot:
    robot_count = 0  # Class variable to keep track of the number of robots created 
                     # robot_count is a class variable, and it's shared among all instances of the class.

    def __init__(self, name, color):
        self.name = name # Instance variable, unique to each robot, and accessed using 'self'
        self.color = color # Instance variable, unique to each robot, and accessed using 'self'
        Robot.robot_count += 1  # Increment the robot count whenever a new robot is created

    @classmethod
    def get_robot_count(cls):
        return cls.robot_count  # Access the class variable using 'cls'
    
# Static method example
class MathUtils:
    # How to use static method to perform a simple addition and multiplication
    # Since these operations don't depend on any instance or class state, we can use static methods.
    @staticmethod
    def add(a, b):
        return a + b

    @staticmethod
    def multiply(a, b):
        return a * b


my_robot1 = Robot("Robo1", "Red")
my_robot2 = Robot("Robo2", "Blue")

print(Robot.get_robot_count())  # Output: 2 (as my_robot1 and my_robot2 are the 2 instances created)
print(MathUtils.add(5, 3))  # Output: 8

# ========================================================
# Example: Class Methods and Static Methods Used Together
# ========================================================
'''
This example demonstrates how class methods and static methods can work together
in a practical scenario. We'll create a Temperature class that can convert between
Celsius and Fahrenheit, using static methods for conversion logic and class methods
for creating instances.
'''

class Temperature:
    """A class to represent temperature with conversion capabilities."""
    
    # Class variable to track all temperature instances created
    instances_created = 0
    
    def __init__(self, celsius):
        """Initialize temperature in Celsius."""
        self.celsius = celsius
        Temperature.instances_created += 1
    
    # Static method: Pure utility function for conversion (doesn't need class or instance)
    @staticmethod
    def celsius_to_fahrenheit(celsius):
        """Convert Celsius to Fahrenheit."""
        return (celsius * 9/5) + 32
    
    # Static method: Pure utility function for conversion (doesn't need class or instance)
    @staticmethod
    def fahrenheit_to_celsius(fahrenheit):
        """Convert Fahrenheit to Celsius."""
        return (fahrenheit - 32) * 5/9
    
    # Static method: Validation logic that doesn't depend on class or instance state
    @staticmethod
    def is_valid_celsius(celsius):
        """Check if temperature is above absolute zero (-273.15°C)."""
        return celsius >= -273.15
    
    # Class method: Alternative constructor that creates instance from Fahrenheit
    @classmethod
    def from_fahrenheit(cls, fahrenheit):
        """Create a Temperature instance from Fahrenheit value."""
        # Uses the static method for conversion
        celsius = cls.fahrenheit_to_celsius(fahrenheit)
        return cls(celsius)
    
    # Class method: Factory method with validation
    @classmethod
    def create_safe(cls, celsius):
        """Create a Temperature instance with validation."""
        # Uses the static method for validation
        if cls.is_valid_celsius(celsius):
            return cls(celsius)
        else:
            raise ValueError(f"Temperature {celsius}°C is below absolute zero!")
    
    # Class method: Get statistics about all instances
    @classmethod
    def get_instance_count(cls):
        """Return the number of Temperature instances created."""
        return cls.instances_created
    
    def display(self):
        """Display temperature in both Celsius and Fahrenheit."""
        # Uses the static method for conversion
        fahrenheit = Temperature.celsius_to_fahrenheit(self.celsius)
        return f"{self.celsius}°C = {fahrenheit}°F"


# Demonstration:
print("=== Creating Temperature Instances ===")

# Regular instantiation
temp1 = Temperature(25)
print(temp1.display())  # Output: 25°C = 77.0°F

# Using class method as alternative constructor (uses static method internally)
temp2 = Temperature.from_fahrenheit(98.6)
print(temp2.display())  # Output: 37.0°C = 98.6°F

# Using class method with validation (uses static method internally)
temp3 = Temperature.create_safe(100)
print(temp3.display())  # Output: 100°C = 212.0°F

# Using static methods directly (without creating instances)
print("\n=== Using Static Methods Directly ===")
print(f"0°C = {Temperature.celsius_to_fahrenheit(0)}°F")  # Output: 0°C = 32.0°F
print(f"32°F = {Temperature.fahrenheit_to_celsius(32)}°C")  # Output: 32°F = 0.0°C
print(f"Is -300°C valid? {Temperature.is_valid_celsius(-300)}")  # Output: False

# Using class method to get statistics
print(f"\n=== Instance Statistics ===")
print(f"Total instances created: {Temperature.get_instance_count()}")  # Output: 3

# Attempting to create invalid temperature (will raise error)
try:
    invalid_temp = Temperature.create_safe(-300)
except ValueError as e:
    print(f"\nError caught: {e}")  # Output: Temperature -300°C is below absolute zero!



# ========================================================
# INHERITANCE AND METHOD OVERRIDING:
# =======================================================
'''
Inheritance allows a new class (called a child class) to inherit attributes and methods 
from an existing class (called a parent class). This promotes code reusability and establishes 
a natural hierarchical relationship between classes.
'''

class Vehicle:
    def move(self):
        return "The vehicle is moving"

class Car(Vehicle):
    def honk(self):
        return "The car is honking"

my_car = Car()
print(my_car.move())  # Output: The vehicle is moving


# Method overriding occurs when a child class provides a specific implementation of a 
# method that is already defined in its parent class. This allows the child class to 
# modify or extend the behavior of the inherited method.

class Vehicle:
    def move(self):
        return "The vehicle is moving"

class Car(Vehicle):
    def move(self):
        return "The car is moving"

my_car = Car()
print(my_car.move())  # Output: The car is moving

# ========================================================
# COMPOSITION:
# ========================================================
'''
Composition is a design principle in object-oriented programming where a class is composed
of one or more objects from other classes, rather than inheriting from them.
In composition, a class can contain instances of other classes as attributes, 
allowing for a flexible and modular design.
'''
# ========================================================
class Engine:
    def start(self):
        return "Engine started"

class Car:
    def __init__(self):
        self.engine = Engine()  # Car has an Engine (composition)
    
    def move(self):
        return "The car is moving"
    
    def start_car(self):
        return self.engine.start()  # Delegating the start action to the Engine class
    
my_car = Car()
print(my_car.start_car())  # Output: Engine started

# In this example, the Car class is composed of an Engine object. 
# The Car class can use the functionality of the Engine class without inheriting from it, 
# demonstrating composition.

# ========================================================
# ABSTRACTION:
# ========================================================
'''
Abstraction is a fundamental concept in object-oriented programming that involves hiding complex implementation details 
and showing only the essential features of an object. It allows developers to focus on what an object does rather than how it does it.
In Python, abstraction is typically achieved through abstract base classes (ABCs) and interfaces.
'''
# ========================================================


class Shape(ABC):

    # Abstract method that must be implemented by any subclass of Shape. This method defines 
    # the interface for calculating the area of a shape, but the actual implementation will 
    # depend on the specific type of shape (e.g., Circle, Rectangle, etc.).
    @abstractmethod
    def area(self):
        pass

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius ** 2

my_circle = Circle(5)
print(my_circle.area())  # Output: 78.5

# In this example, the Shape class is an abstract base class with an abstract method area().
# The Circle class inherits from Shape and provides a concrete implementation of the area() method.


# ========================================================
# MULTIPLE INHERITANCE:
# ========================================================
'''
multiple inheritance is a feature in object-oriented programming where a class can inherit 
attributes and methods from more than one parent class. This allows a child class to combine 
the functionality of multiple classes, but it can also lead to complexity and ambiguity if not 
used carefully.
'''
# ========================================================

class A:
    def method_a(self):
        return "Method A from class A"

class B:
    def method_b(self):
        return "Method B from class B"

class C(A, B):
    def method_c(self):
        return "Method C from class C"

obj = C()
print(obj.method_a())  # Output: Method A from class A
print(obj.method_b())  # Output: Method B from class B
print(obj.method_c())  # Output: Method C from class C


# ========================================================
# ACCESS MODIFIERS:
# ========================================================
'''
In Python, access modifiers are not strictly enforced like in other programming languages (e.g., Java or C++).
However, Python uses naming conventions to indicate the intended level of access:
- Public: No prefix (e.g., `public_variable`)
- Protected: Single underscore prefix (e.g., `_protected_variable`)
- Private: Double underscore prefix (e.g., `__private_variable`)

These conventions help indicate the intended visibility of attributes and methods.
'''

class MyClass:
    def __init__(self):
        self.public_var = "I am public"
        self._protected_var = "I am protected"
        self.__private_var = "I am private"

    def get_private_var(self):
        return self.__private_var

obj = MyClass()
print(obj.public_var)  # Output: I am public
print(obj._protected_var)  # Output: I am protected
print(obj.get_private_var())  # Output: I am private


# Note: While you can access the protected variable (with a single underscore) from outside the class, 
# it's generally discouraged as it indicates that it is intended for internal use. The private variable 
# (with double underscores) is name-mangled to prevent accidental access, but it can still be accessed 
# using a special syntax if needed (getter and setter methods are typically used for this purpose).



# ========================================================
# CLASS as a Decorator:
# ========================================================
'''
In Python, a class can be used as a decorator. When a class is used as a decorator, 
it must define the `__call__` method, which makes instances of the class callable.
This allows the decorator to be applied to functions or methods.
When you use a class as a decorator, you create an instance of the class and then call it 
as a function with the function to be decorated.

'''
# ========================================================
# Class as decorator- withot arguments:
# ========================================================

# 1. Define a class that will act as a decorator. This class should implement the `__call__` method, 
# which will be called when the decorator is applied to a function.
# 2. Apply the decorator to a function using the @ symbol.
# 3. Call the decorated function.

class TrackExecutions:
    """A decorator that counts how many times a function is called."""
    
    def __init__(self, func):
        # 1. The original function is passed to __init__
        functools.update_wrapper(self, func)
        self.func = func
        self.num_calls = 0  # We can easily maintain state!

    def __call__(self, *args, **kwargs):
        # 2. This is triggered when the decorated function is called
        self.num_calls += 1
        print(f"Call #{self.num_calls} for '{self.func.__name__}'")
        return self.func(*args, **kwargs)


@TrackExecutions
def say_hello(name):
    print(f"Hello, {name}!")

say_hello("Alice")
say_hello("Bob")



# ========================================================
# Class as decorator- with arguments:
# ========================================================
# 1. Define a class that will act as a decorator and accept arguments in its `__init__` method.
# 2. Implement the `__call__` method to perform the desired behavior when the decorated function is called.
# 3. Apply the decorator to a function using the @symbol, passing any necessary arguments.
# 4. Call the decorated function.
# ========================================================
class Repeat:
    """A decorator that repeats a function 'n' times."""
    
    def __init__(self, n):
        # 1. The decorator arguments are passed to __init__
        self.n = n

    def __call__(self, func):
        # 2. The function to be decorated is passed to __call__
        
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            # 3. The actual wrapper logic
            result = None
            for i in range(self.n):
                print(f"Execution {i+1} of {self.n}:")
                result = func(*args, **kwargs)
            return result
            
        # We return the wrapper function
        return wrapper


@Repeat(n=3)
def greet(name):
    print(f"Greetings, {name}!\n")

greet("Bob")
greet("Alice")

# ========================================================
# PRACTICE PROBLEM: Smart Home System
# ========================================================
"""
Create a smart home system using the concepts you've learned:

REQUIREMENTS:
1. Create an abstract base class 'SmartDevice' with:
   - Abstract method 'operate()'
   - A method 'get_status()' that returns device status
   - Private attribute '__device_id' with getter/setter methods

2. Create concrete classes that inherit from SmartDevice:
   - 'SmartLight' with brightness control (0-100)
   - 'SmartThermostat' with temperature control
   - 'SmartSpeaker' with volume control and playlist

3. Create a 'SmartHome' class that uses composition to manage multiple devices

4. Create a decorator 'log_device_action' that logs when devices are operated

5. Implement a class decorator 'DeviceMonitor' that tracks device usage statistics

BONUS CHALLENGES:
- Add multiple inheritance with a 'WifiEnabled' mixin class
- Use class methods and static methods appropriately
- Implement proper encapsulation with private attributes
- Add method overriding for different device behaviors

Your task: Implement the complete system and demonstrate it works by:
- Creating various smart devices
- Adding them to a smart home
- Operating the devices and showing the logging/monitoring works
"""

# Start your implementation here:
# Hint: You'll need to import ABC and abstractmethod from abc module

# Decorator to log device actions
def log_device_action(func):
    
    @functools.wraps(func)
    def wrapper(self, *args, **kwargs):
        print(f"[LOG] {self.__class__.__name__} {self.__get_device_id()} - {func.__name__} called with args= {args} kwargs= {kwargs}")
        return func (self, *args, **kwargs)
    
    return wrapper


# Class decorator for monitoring usage statistics:
def DeviceMonitor(cls):
    # add class-level dictionary to track usage per device id:
    cls.usage_stats = {}

    orig_init = cls.__init__
    # They didn't use a wrapper function here because they are directly replacing the __init__ method
    # A wrapper would create an extra layer of function calls, but since they need modify the class
    # itself (not just wrap individual methods or calls), they directly replace the method

    def __init__(self, *args, **kwargs):
        orig_init(self, *args, **kwargs)

        # register new instnce in the stats:
        cls.usage_stats [self.get_device_id()]= 0
    cls.__init__= __init__

    if hasattr(cls, 'operate'):
        orig_operate = cls.operate

        # Here they do use @functools.wraps because they're creating a wrapper for the operate method
        # This peserves the original method's metadata (name, docstring, etc)
        @functools.wraps(orig_operate)
        def operate(self, *args, **kwargs):
            cls.usage_stats[self.get_device_id()] +=1
            return orig_operate(self, *args, **kwargs)
        cls.operate = operate

    @classmethod
    def get_usage_stats(cls_inner):
        return dict(cls_inner.usage_stats)
    cls.get_usage_stats = get_usage_stats

    return cls

# Mixin for wifi capability:
class WifiEnabled:
    def __init__(self, *args, **kwargs):
        self.connected = False
        super().__init__(*args, **kwargs)

    def connect(self):
        self.connected = True
        return f"{self.__class__.__name__} {self.get_device_id()} connected to wifi"
    