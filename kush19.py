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

#Given an integer,n , and n space-separated integers as input, create a tuple, , of those  integers. Then compute and print the result of hash(t).
if __name__ == '__main__':
    n = int(input())
    integer_list = map(int, input().split())
    t=tuple(integer_list)
    print(hash(t))

Consider a list (list = []). You can perform the following commands:

#insert i e: Insert integer  at position .
#print: Print the list.
#remove e: Delete the first occurrence of integer .
#append e: Insert integer  at the end of the list.
#sort: Sort the list.
#pop: Pop the last element from the list.
#reverse: Reverse the list.
#Initialize your list and read in the value of  followed by  lines of commands where each command will be of the  types listed above. Iterate through each command in order and perform the corresponding operation on your list.
if __name__ == '__main__':
    N = int(input())
    L=[]
    for i in range(0,N):
        cmd=input().split();
        if cmd[0]=="insert":
            L.insert(int(cmd[1]),int(cmd[2]))
        elif cmd[0]=="append":
            L.append(int(cmd[1]))
        elif cmd[0]=="pop":
            L.pop();
        elif cmd[0]=="print":
            print(L)
        elif cmd[0]=="remove":
            L.remove(int(cmd[1]))
        elif cmd[0]=="sort":
            L.sort();
        else:
            L.reverse();
