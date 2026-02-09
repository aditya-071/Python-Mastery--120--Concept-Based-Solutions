class student:
 def __init__(self,rollno,name,fee):
  self.rollno=rollno
  self.name=name
  self.fee=fee
 def display(self):
  print("student rollno=",self.rollno)
  print("student name=",self.name)
  print("student fee=",self.fee)
rollno=int(input("Enter roll number:"))
name=input("Enter name:")
fee=int(input("Enter fee:"))

s=student(rollno,name,fee)
s.display()