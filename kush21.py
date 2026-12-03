class result:
    def __init__(self, name, sub1, sub2, sub3, sub4, sub5, sub6):
        self.name = name
        self.sub1 = sub1
        self.sub2 = sub2
        self.sub3 = sub3
        self.sub4 = sub4
        self.sub5 = sub5
        self.sub6 = sub6

    def grade(self):
        total = int(((self.sub1 + self.sub2 + self.sub3 + self.sub4 + self.sub5 + self.sub6)/600) * 100)
        print("The total score is: ", total)
        if total >=  90:
            return "A"
        elif total >= 80:
            return "B"
        elif total >= 70:
            return "C"
        else:
            return "D"
    def is_passed(self):
        total = int(((self.sub1 + self.sub2 + self.sub3 + self.sub4 + self.sub5 + self.sub6)/600) * 100)
        if total >= 40:
            print("The student has passed the exam.")
            return True
        else:
            print("The student has failed the exam.")
            return False
        

    def calculate_average(self):
        average = (self.sub1 + self.sub2 + self.sub3 + self.sub4 + self.sub5 + self.sub6) / 6
        return average
class student_details:
    def __init__(self):
        self.name = input("Enter the student name: ")
        self.sub1 = float(input("Enter the student's first subject score: "))
        self.sub2 = float(input("Enter the student's second subject score: "))
        self.sub3 = float(input("Enter the student's third subject score: "))
        self.sub4 = float(input("Enter the student's fourth subject score: "))
        self.sub5 = float(input("Enter the student's fifth subject score: "))
        self.sub6 = float(input("Enter the student's sixth subject score: "))
class main:
    while(True):
        print("--------------student report card----------------")
        k = student_details()
        l= result(k.name, k.sub1, k.sub2, k.sub3, k.sub4, k.sub5, k.sub6)
        print("The student name is: ", l.name)
        print("The student's grade is: ", l.grade())
        print("The student's average score is: ", l.calculate_average(), "\n")
        l.is_passed()
                

