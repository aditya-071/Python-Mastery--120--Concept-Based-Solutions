#In program create a class Loan before the code of Payslip class. In Loan class 
#create a method setLoan() which is used to initialize amt variable. Now inherit Loan 
#class in Payslip class and in netSalary() method also print salary on hand as 
#(bs+hra+da-amt). This is an example of hybrid inheritance.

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
class loan():
	def setloan(self,amt):
		self.amt=amt
class payslip(payroll,loan):
	def netsalary():
		soh=float(print(self.bs+self.hra+self.da-amt))
		print("net salary :",soh)
eid=input("enter id :")
ename=input("enter name :")
bs=int(input("Enter basic salary :"))
hra=int(input("enter hra :"))
da=int(input("enter da :"))
amt=int(input("Enter the amount :"))

ns=payslip()
ns.setpayroll(bs,hra,da)
ns.getpayroll()
ns.setloan(amt)
ns.netsalary

