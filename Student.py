class Student:
    def __init__(self):
        self.rollno = 0
        self.name = ""
        self.score = 0

    def getinfo(self):
        self.rollno = int(input("Enter roll no:"))
        self.name = input("Enter name:")
        self.score = float(input("Enter score:"))

    def showinfo(self):
        print("Roll No:", self.rollno)
        print("Name:", self.name)
        print("Score:", self.score)

s1 = Student()
s1.getinfo()
s1.showinfo()