def kushal(func):
    def wrapper(a,b):
        print(f"kushal'{func.__name__}' function is executed")
        func(a,b)
    return wrapper
@kushal
def addition(a,b):   
    print(a+b)

addition(1,2)