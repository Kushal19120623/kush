#exception handling
a=89
b=10

try:
    print(a/b)
except :
    print("Division by zero is not allowed.")
else:
    print("Division successful.")
finally:
    print("This block is always executed.")

k=input("Enter a name: ")
try:
    k!="kushal"
    raise Exception("you can only marry kushal please select him")
except :
    print(f"kushal is ready to marry you")

finally:
    print("This block is always executed.")
