#match case
from kush13 import func


i=int(input("Enter a number: "))

match i:
    case 1:
        print("One")
    case 2:
        print("Two")
    case 3:
        print("Three")
    case _:
        print("Other")

exit()
#decorators
def decorator_name(func):
    def wrapper():
        print("editing before function execution")
        func()
        print("editing after function execution")
    return wrapper
@decorator_name
def welcome():
    print("function is executed")
@decorator_name
def bye():
    print("bye function is executed")

bye()


def kushal(func):
    def wrapper(a,b):
        print(f"kushal'{func.__name__}' function is executed")
        func(a,b)
    return wrapper

@kushal
def addition(a,b):
   
    print(a+b)