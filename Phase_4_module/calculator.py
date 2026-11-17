def add (a, b):
    return a + b

def sub (a, b):
    return a - b

def mul (a, b):
    return a * b


if __name__ == "__main__":
    print("This module is being run directly.")
    print("Testing the calculator functions:")
    print("Addition of 10 and 5:", add(10, 5))
    print(__name__)

else:
    print("This module is being imported.")
    print(__name__)