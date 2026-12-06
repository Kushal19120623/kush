#importing necessary libraries
import kush25
def generate_random_number():
    return kush25.pi()
def generate_greeting():
    return kush25.kushal()
k=generate_random_number()
l=generate_greeting()
print("Random number generated:", k)
print("Greeting message:", l)
import wikipedia
print(wikipedia.summary("AB de Villiers"))