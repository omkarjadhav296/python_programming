# import sys

# while True:
#     response = input("Type 'exit' to quit: ")
#     if response == 'exit':
#         sys.exit()  # Stops the program immediately
#     print(f"You typed {response}.")


# Executing module as a script:
'''
Executing a module as a script is a common practice in Python. 
When you run a Python file directly, the code within that file is executed. 
However, if you import that file as a module in another script, the code will not be executed immediately.
To allow a module to be executed as a script, you can use the following conditional statement:
if __name__ == "__main__":
    # Code to execute when the module is run as a script
    print("This module is being run directly.")

When you run the module directly, the code inside the if block will be executed.

'''

import calculator
import Calculator_1 

addition = calculator.add(10, 5)
print("Addition:", addition)

division= Calculator_1.div(10,5)
print("Division:", division)

print ("\n"+ 40*"="+ "\n Packaging Modules in Python\n"+ 40*"="+"\n")

'''
Packaging Modules in Python:
In Python, you can organize your code into packages, which are directories containing multiple modules.
A package is a way to structure your code and make it easier to manage.

# The Magic file __init__.py:
=============================
* To make Python treat a regular folder as a package (so you can import from it), 
you traditionally need to put a file named __init__.py inside that folder.

* To create a package, you need to create a directory and include an __init__.py file in that directory. 
The __init__.py file can be empty or contain initialization code for the package. Just its presence allows 
Python to treat the directory as a package.
For example, if you have a directory structure like this:
```
my_package/
    __init__.py
    module1.py
    module2.py
    sub_package/
        __init__.py
        sub_module1.py
        sub_module2.py

You can import modules from the package using dot notation. For example:

from my_package import module1
from my_package.sub_package import sub_module1
import my_package.module1

'''