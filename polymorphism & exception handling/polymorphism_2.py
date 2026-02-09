'''Write a program in python to create a class with name Bank. In Bank class create a
method interest() which return 0 value. Now override interest method in class Sbi
and Pnb.'''
class bank:
 def interest(self):
  return 0
#other methods
class sbi(bank):
 def interest(self):
  return 6.5

class pnb(bank):
 def interest(self):
  return 7.4

bank=bank()
sbi=sbi()
pnb=pnb()

print("our interest rate is: ",bank.interest())
print("our interest rate is: ",sbi.interest())
print("our interest rate is: ",pnb.interest())