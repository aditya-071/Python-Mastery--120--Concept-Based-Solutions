# Write a python program to create a class named Base. In Base class create a method 
#showBase(), this method display a message ‘This message from base class’. By 
#inheriting Base class now create a class named Derived. In Derived class create a 
#method showDerived(), this method display a message ‘This message from derived 
#class’. Now test Base and Derived class.

class base():
	def showBase(self):
		print("This message is from base class")
class Derived(base):
	def shownDerived(self):
		print("This message is from derived class")
dc=Derived()
dc.shownDerived()
dc.showBase()