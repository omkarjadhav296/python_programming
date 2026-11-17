def div (a,b):
        return a/b


if __name__== "__main__":
    print("This is Calculator_1 Script")
    print("This is Calculator_1 Module")
    print("Division of 10 and 5:", div(10, 5))
    print(__name__)

else:
    print("This module is being imported")
    print(__name__)