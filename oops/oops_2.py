class employee:
 def setvalue(self,empid,empname,salary):
  self.empid=empid
  self.empname=empname
  self.salary=salary
 def display(self):
  print("employee id=",self.empid)
  print("employee name=",self.empname)
  print("salary=",self.salary)
e=employee()
empid=int(input("enter id:"))
empname=input("enter name:")
salary=int(input("enter salary:"))
e.setvalue(empid,empname,salary)
e.display()