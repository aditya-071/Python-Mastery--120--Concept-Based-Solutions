#Write a python program to demonstrate super keyword.       # SUPER CLASS

class boy:
    def __init__(self, name):
        self.name = name
    def show(self):
        print("Name:", self.name)
class Student(boy):
    def __init__(self, name, rollno):
        super().__init__(name) 
        self.rollno = rollno
    def show(self):
        super().show()  
        print("Roll No:", self.rollno)
s = Student("alex", 101)
s.show()
