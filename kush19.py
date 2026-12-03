#getter and setter methods
class student:
    def __init__(self, name, age, grade):
        self.__name = name
        self.__age = age
        self.__grade = grade

    # Getter methods
    def get_name(self):
        return self.__name

    def get_age(self):
        return self.__age

    def get_grade(self):
        return self.__grade

    def set_name(self, name):
        self.__name = name

    def set_age(self, age):
        self.__age = age

    def set_grade(self, grade):
        self.__grade = grade

    def display_info(self):
        print(f"Name: {self.__name}, Age: {self.__age}, Grade: {self.__grade}")

kushal = student("Kushal", 20, "A")
kushal.display_info()
print(kushal.get_name())
kushal.set_name("Kushal Sharma")
print(kushal.get_name())

#method overloading
class calculator:
    def add(self, a, b, c=0):
        return a + b + c   

l= calculator()
print(l.add(5, 10))      # Output: 15
print(l.add(5, 10, 15))   # Output: 30


#method overriding
class animal:
    def sound(self):
        print("Animal makes a sound")

class dog(animal):
    def sound(self):
        print("Dog barks")

k=dog()
k.sound()  # Output: Dog barks

#super keyword
class parent:
    def greet(self):
        print("Hello from parent class")

class child(parent):
    def greet(self):
        super().greet()  # Call the parent class method
        print("Hello from child class")

k=child()
k.greet()
