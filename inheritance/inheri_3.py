#Write a python program to create a class Employee. In Employee class take two instance variables empid and empname. In Employee #class create two methods setEmployee() and getEmployee(). setEmployee() method is used to initialize instance variables empid #and #empname whereas getEmployee() method is used to display values of empid and empname. By inheriting Employee class create a #new #class Payroll. In Payroll class create three instance variables bs, hra and da. In Payroll class create two methods #setPayroll() #and getPayroll(). setPayroll() method is used to initialize variables bs, hra and da whereas getPayroll() method #is used #todisplay values of bs, hra and da. Now by inheriting Payroll class create a new class Payslip. In Payslip class #create a method #named netSalary() which displays net salary with addition of basic salary, hra and da. Now test Payslip class. #This is an example #of multilevel inheritance. 

class employee:
	def setemployee(self,empid,empname):
		self.empid=empid
		self.empname=empname
	def getemployee(self):
		print("Enter employee id :",self.empid)
		print("Enter emoloyee name :",self.empname)
class payroll(employee):
	def setpayroll(self,bs,hra,da):
		self.bs=bs
		self.hra=hra
		self.da=da
	def getpayroll(self):
		print("Enter Basic salary :",self.bs)
		print("Enter house rent allowence :",self.hra)
		print("Enter dearness allowence :",self.da)
class payslip(payroll):
	def netsalary(self):
		ns=float(print(self.bs+self.hra+self.da))
		print("net salary :",ns)
eid=input("enter id :")
ename=input("enter name :")
bs=int(input("Enter basic salary :"))
hra=int(input("enter hra :"))
da=int(input("enter da :"))

nets=payslip()
nets.setemployee(eid,ename)
nets.getemployee()
nets.setpayroll(bs,hra,da)
nets.getpayroll()
nets.netsalary()
	
	
