#Write a python program to create a class with name ‘Bank’. In Bank class take three 
#instance variables acno, name and balance. Create a parameterized constructor to 
#initialize instance variables. Now create following methods in Bank class:- 
#i. deposit() – This method is used to deposit() money in account. 
#ii. withdraw() – This method is used to withdraw money from account after checking balance. 
#iii.enquiry():- This method provide balance enquiry.

class bank:
	def __init__(self,acno,name, balance):
		self.acno=acno
		self.name=name
		self.balance=balance
	def deposit(self,amount):
		self.balance+=amount
		print("amount deposited successfully")	
		
	def withdraw(self,amount):
		if amount <= self.balance:
			self.balance-=amount
			print("amount withdrawn successfully")
		else:
			print("incorrect ammount")
	def enquiry(self):
		print("Account balance :",self.balance)
acc1=bank(7080,"Lipakshi",10000)

acc1.enquiry()
acc1.deposit(5000)
acc1.enquiry()
acc1.withdraw(3000)
acc1.enquiry()
acc1.withdraw(10000)


		